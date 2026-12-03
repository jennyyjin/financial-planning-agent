"""Structured temporal memory: a ledger of facts with their source, timing and status.

Each fact is one profile item (an income source, an expense, a debt, a goal, ...) or
one profile object (retirement, overall savings target, savings balance). A fact
records the message it came from, when it was observed, when it takes effect, and
whether it is current, superseded by a newer value, or removed. Corrections keep the
old value in the history instead of overwriting it.

The extractor sees the current facts, the recent history and the latest exchange.
After each extraction the pipeline calls `observe_profile`, which updates the ledger.
Items are matched by name, as in `finagent.diff`, so a renamed item counts as one
removal plus one addition.
"""

from __future__ import annotations

import json
from datetime import datetime
from typing import Any, Optional

from finagent.diff import LIST_SECTIONS, OBJECT_SECTIONS, SCALARS, _key
from finagent.llm import Message
from finagent.memory.base import MemoryStrategy, Role, Turn, current_date_line, estimate_tokens
from finagent.schema import FinancialProfile, MemoryMethod

DEFAULT_MAX_HISTORY = 20


def _compact(value: Any) -> Any:
    """Drop nulls and empty lists so facts stay short."""
    if isinstance(value, dict):
        return {k: _compact(v) for k, v in value.items() if v is not None and v != []}
    if isinstance(value, list):
        return [_compact(v) for v in value]
    return value


def profile_facts(profile: FinancialProfile) -> dict[str, tuple[str, str, Any]]:
    """Fact key -> (section, name, value) for every item and object in the profile."""
    data = profile.model_dump(mode="json", exclude={"meta"})
    facts: dict[str, tuple[str, str, Any]] = {}
    for section, name_field in LIST_SECTIONS.items():
        for item in data[section]:
            key, n = f"{section}:{_key(item[name_field])}", 2
            base = key
            while key in facts:  # same name twice: keep both
                key, n = f"{base} {n}", n + 1
            facts[key] = (section, item[name_field], _compact(item))
    for section in (*OBJECT_SECTIONS, *SCALARS):
        if data[section] is not None:
            facts[section] = (section, section, _compact(data[section]))
    return facts


class StructuredMemory(MemoryStrategy):
    method = MemoryMethod.structured_temporal

    def __init__(self, facts: Optional[list[dict]] = None, pending: Optional[list[Turn]] = None,
                 next_index: int = 1, max_history: int = DEFAULT_MAX_HISTORY):
        self.facts: list[dict] = list(facts or [])  # every version of every fact, oldest first
        self.pending: list[Turn] = list(pending or [])  # the latest exchange
        self.next_index = next_index
        self.max_history = max_history
        self.context_tokens = 0

    def _add(self, role: Role, text: str, timestamp: datetime) -> Turn:
        turn = Turn(self.next_index, role, text, timestamp)
        self.pending.append(turn)
        self.next_index += 1
        return turn

    def add_user_turn(self, text: str, timestamp: datetime) -> Turn:
        # The previous exchange is already in the ledger; keep only the assistant turns that lead into this message.
        last_user = max((i for i, t in enumerate(self.pending) if t.role == "user"), default=-1)
        self.pending = self.pending[last_user + 1:]
        return self._add("user", text, timestamp)

    def add_assistant_turn(self, text: str, timestamp: datetime) -> Turn:
        return self._add("assistant", text, timestamp)

    def current(self) -> dict[str, dict]:
        return {f["key"]: f for f in self.facts if f["status"] == "current"}

    def observe_profile(self, profile: FinancialProfile) -> None:
        user_turns = [t for t in self.pending if t.role == "user"]
        turn = user_turns[-1] if user_turns else None
        source = turn.index if turn else None
        observed = turn.timestamp.isoformat() if turn else None
        now = self.current()
        new = profile_facts(profile)
        for key, (section, name, value) in new.items():
            old = now.get(key)
            if old is not None and old["value"] == value:
                continue
            if old is not None:
                old.update(status="superseded", ended_turn=source)
            effective = value.get("effective_date") if isinstance(value, dict) else None
            self.facts.append({"key": key, "section": section, "name": name, "value": value, "status": "current",
                               "source_turn": source, "observed": observed, "effective": effective,
                               "ended_turn": None})
        for key, old in now.items():
            if key not in new:
                old.update(status="removed", ended_turn=source)

    @staticmethod
    def _line(f: dict) -> str:
        when = f"from message {f['source_turn']}"
        if f["observed"]:
            when += f", recorded {f['observed'][:10]}"
        if f["effective"]:
            when += f", takes effect {f['effective']}"
        if f["status"] != "current":
            when += f", {f['status']} at message {f['ended_turn']}"
        label = f["section"] if f["name"] == f["section"] else f"{f['section']} \"{f['name']}\""
        return f"- {label}: {json.dumps(f['value'], separators=(',', ':'))} [{when}]"

    def extraction_context(self) -> list[Message]:
        if not self.pending:
            raise ValueError("No turns recorded yet.")
        current = [f for f in self.facts if f["status"] == "current"]
        history = [f for f in self.facts if f["status"] != "current"][-self.max_history:]
        content = (
            f"{current_date_line(self.pending[-1].timestamp)}\n\n"
            "Known facts from earlier messages. Keep each one unless the latest messages change or end it.\n"
            + ("\n".join(self._line(f) for f in current) or "(none yet)")
            + "\n\nEarlier values that were replaced or removed (history only, do not restore them):\n"
            + ("\n".join(self._line(f) for f in history) or "(none)")
            + "\n\nLatest messages (these override the known facts):\n"
            + "\n".join(t.render() for t in self.pending)
        )
        self.context_tokens = estimate_tokens(content)
        return [Message(role="user", content=content)]

    def stats(self) -> dict[str, Any]:
        statuses = [f["status"] for f in self.facts]
        return {"context_tokens": self.context_tokens, "current_facts": statuses.count("current"),
                "superseded_facts": statuses.count("superseded"), "removed_facts": statuses.count("removed")}

    def state(self) -> dict[str, Any]:
        return {"method": self.method.value, "facts": self.facts, "pending": [t.to_dict() for t in self.pending],
                "next_index": self.next_index, "max_history": self.max_history}

    @classmethod
    def load(cls, state: dict[str, Any]) -> StructuredMemory:
        return cls(state["facts"], [Turn.from_dict(t) for t in state["pending"]], state["next_index"],
                   state.get("max_history", DEFAULT_MAX_HISTORY))
