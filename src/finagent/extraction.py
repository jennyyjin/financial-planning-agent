"""Memory context -> FinancialProfile.

The extractor rebuilds the whole current profile from the memory context every
turn. The LLM writes everything except `meta`, which the caller provides. The
reply is validated against the schema; invalid replies are sent back to the
model with the errors, up to `max_retries` times.
"""

from __future__ import annotations

import copy
import json
import logging
from functools import lru_cache
from pathlib import Path
from typing import Optional

from pydantic import ValidationError

from finagent.llm import ChatModel, LLMError, Message, UsageLog, complete, parse_json
from finagent.schema import DebtType, ExpenseCategory, FinancialProfile, Frequency, Meta, json_schema

PROMPT_PATH = Path(__file__).resolve().parents[2] / "prompts" / "input" / "extract_profile.md"
DEFAULT_MAX_RETRIES = 2
logger = logging.getLogger(__name__)
MAX_REPORTED_ERRORS = 20


class ExtractionError(RuntimeError):
    """The model did not produce a valid profile within the retry budget."""


def body_schema() -> dict:
    """The FinancialProfile JSON Schema without `meta`, which the LLM doesn't write."""
    schema = copy.deepcopy(json_schema())
    schema["properties"].pop("meta")
    schema["required"] = [r for r in schema.get("required", []) if r != "meta"]
    for name in ("Meta", "MemoryMethod"):
        schema.get("$defs", {}).pop(name, None)
    if not schema["required"]:
        schema.pop("required")
    return schema


@lru_cache(maxsize=1)
def system_prompt() -> str:
    try:
        template = PROMPT_PATH.read_text()
    except FileNotFoundError as exc:
        raise FileNotFoundError(
            f"Extraction prompt not found at {PROMPT_PATH}. Run from a source checkout or an editable install."
        ) from exc
    return template.replace("{{SCHEMA}}", json.dumps(body_schema(), indent=2))


_LABELS = (("recurring_expenses", "category", ExpenseCategory), ("one_time_expenses", "category", ExpenseCategory),
           ("debts", "type", DebtType))


_FREQUENCY_WORDS = {
    "week": "weekly", "per week": "weekly", "a week": "weekly",
    "bi-weekly": "biweekly", "bi weekly": "biweekly", "fortnightly": "biweekly", "every two weeks": "biweekly",
    "every other week": "biweekly",
    "semi-monthly": "semimonthly", "semi monthly": "semimonthly", "twice a month": "semimonthly",
    "twice monthly": "semimonthly",
    "month": "monthly", "per month": "monthly", "a month": "monthly",
    "quarter": "quarterly", "every three months": "quarterly", "every 3 months": "quarterly",
    "yearly": "annual", "annually": "annual", "year": "annual", "per year": "annual", "a year": "annual",
}
_FREQUENCY_SECTIONS = ("income", "recurring_expenses")


def coerce_labels(body: dict) -> dict:
    """Fix labels outside the schema's lists (in place) instead of failing the whole profile on one item.

    An unknown expense category or debt type becomes 'other'. A frequency written as a synonym ("yearly",
    "bi-weekly") is mapped to its value; any other frequency ("irregular", "per project") becomes null, so the
    completeness check asks about it rather than the extraction failing.
    """
    for section, key, enum in _LABELS:
        items = body.get(section)
        if not isinstance(items, list):
            continue
        allowed = {e.value for e in enum}
        for item in items:
            if isinstance(item, dict) and isinstance(item.get(key), str) and item[key] not in allowed:
                item[key] = "other"
    frequencies = {f.value for f in Frequency}
    for section in _FREQUENCY_SECTIONS:
        for item in body.get(section) or []:
            value = item.get("frequency") if isinstance(item, dict) else None
            if isinstance(value, str) and value not in frequencies:
                item["frequency"] = _FREQUENCY_WORDS.get(value.strip().lower())
    for section in ("recurring_expenses", "one_time_expenses"):  # "both", "savings": unknown, so null
        for item in body.get(section) or []:
            if isinstance(item, dict) and isinstance(item.get("need_or_want"), str):
                value = item["need_or_want"].strip().lower()
                item["need_or_want"] = value if value in ("need", "want") else None
    return body


def _describe(exc: Exception) -> str:
    if isinstance(exc, ValidationError):
        errors = exc.errors()
        lines = [f"- {'/'.join(str(p) for p in e['loc'])}: {e['msg']}" for e in errors[:MAX_REPORTED_ERRORS]]
        if len(errors) > MAX_REPORTED_ERRORS:
            lines.append(f"- ... and {len(errors) - MAX_REPORTED_ERRORS} more")
        return "The JSON does not match the schema:\n" + "\n".join(lines)
    return str(exc)


def _retry_message(exc: Exception) -> Message:
    # A reply that isn't JSON at all is usually one that ran long (a "changes" list covering a whole long
    # conversation), so ask for a short one. Schema errors keep the original wording.
    shorter = " Use an empty `changes` list this time." if isinstance(exc, LLMError) else ""
    return Message(
        role="user",
        content=f"Your previous reply was not valid.\n{_describe(exc)}\n"
        f"Reply with the corrected, complete JSON object only.{shorter}",
    )


def extract_profile(
    model: ChatModel,
    context: list[Message],
    meta: Meta,
    *,
    log: Optional[UsageLog] = None,
    max_retries: int = DEFAULT_MAX_RETRIES,
) -> FinancialProfile:
    """Rebuild the profile from `context` (a memory strategy's extraction context)."""
    messages = [Message(role="system", content=system_prompt()), *context]
    last_error: Optional[Exception] = None
    last_body: Optional[dict] = None
    for _ in range(max_retries + 1):
        try:
            text = complete(model, messages, tag="extract", log=log).text
        except LLMError as exc:  # empty reply: ask again
            last_error = exc
            continue
        try:
            body = parse_json(text)
            body.pop("meta", None)  # the caller owns meta
            body.pop("changes", None)  # the model's notes on what later messages changed, not part of the profile
            coerce_labels(body)
            last_body = body
            return FinancialProfile.model_validate({**body, "meta": meta.model_dump()})
        except (LLMError, ValidationError) as exc:
            last_error = exc
            messages = [*messages, Message(role="assistant", content=text), _retry_message(exc)]
    if last_body is not None:
        salvaged = salvage_profile(last_body, meta)
        if salvaged is not None:
            logger.warning("Extraction kept a partial profile after %d attempts: %s",
                           max_retries + 1, _describe(last_error))
            return salvaged
    raise ExtractionError(f"No valid profile after {max_retries + 1} attempts. Last error: {_describe(last_error)}")


def salvage_profile(body: dict, meta: Meta, *, rounds: int = 5) -> Optional[FinancialProfile]:
    """Validate `body` after clearing only the fields the schema rejects, so one bad item doesn't lose the profile.

    A rejected field inside a list item is set to null (or removed, if the schema has no such field); if the
    schema doesn't allow null there, the item is dropped. A rejected top-level field is removed, so it takes its default. Returns None if that isn't enough.
    """
    body = copy.deepcopy(body)
    nulled: set[tuple] = set()
    for _ in range(rounds):
        try:
            return FinancialProfile.model_validate({**body, "meta": meta.model_dump()})
        except ValidationError as exc:
            drop: dict[str, set[int]] = {}
            for err in exc.errors():
                loc = tuple(err["loc"])
                if not loc or loc[0] == "meta":
                    return None
                section = loc[0]
                if len(loc) >= 3 and isinstance(loc[1], int) and isinstance(body.get(section), list):
                    item = body[section][loc[1]]
                    if err["type"] == "extra_forbidden" and isinstance(item, dict):
                        item.pop(loc[2], None)  # a key the schema doesn't have: remove it, keep the item
                    elif loc[:3] in nulled or not isinstance(item, dict):
                        drop.setdefault(section, set()).add(loc[1])
                    else:
                        _clear(item, loc[2:])
                        nulled.add(loc[:3])
                elif len(loc) == 2 and isinstance(loc[1], int) and isinstance(body.get(section), list):
                    drop.setdefault(section, set()).add(loc[1])
                elif len(loc) >= 2 and isinstance(body.get(section), dict):
                    _clear(body[section], loc[1:])
                else:
                    body.pop(section, None)
            for section, idxs in drop.items():
                body[section] = [x for i, x in enumerate(body[section]) if i not in idxs]
    return None


def _clear(item: dict, loc: tuple) -> None:
    """Set the field at `loc` (a path inside `item`) to null; a nested path clears its first key."""
    if isinstance(item, dict) and loc and isinstance(loc[0], str):
        item[loc[0]] = None
