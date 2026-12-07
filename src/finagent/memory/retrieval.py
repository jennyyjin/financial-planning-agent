"""Transcript retrieval: the extractor sees the latest exchange plus the most relevant earlier ones.

The transcript is split into exchanges: a user message together with the assistant
messages just before it (e.g. the follow-up question it answers). Earlier exchanges
are ranked with BM25, once against the latest message and once per profile section,
so each section keeps its best evidence. No extra LLM calls are made.
"""

from __future__ import annotations

import math
import re
from collections import Counter
from datetime import datetime
from typing import Any, Optional

from finagent.llm import Message
from finagent.memory.base import MemoryStrategy, Role, Turn, current_date_line, estimate_tokens
from finagent.schema import MemoryMethod

DEFAULT_TOP_K = 16  # tuned on the dev conversations (11-14): 4 lost most of a long profile
SECTION_QUERIES = {
    "income": "income salary pay paycheck take home net gross job earn raise laid off unemployment",
    "expenses": "rent bill utilities groceries subscription membership spend dining insurance phone class",
    "one_time": "one time wedding repair trip purchase upcoming expense",
    "debts": "debt loan credit card apr interest balance minimum payment paid off",
    "goals": "save saving goal fund target deadline emergency down payment trip",
    "retirement": "retire retirement 401k ira age contribution pension",
    "savings": "savings balance account inheritance windfall have saved",
}
STOPWORDS = frozenset(
    "a an and are as at be but by for from have i i'm im in is it its my of on or so that the this to was we with you "
    "your me about just also now".split()
)


def tokenize(text: str) -> list[str]:
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOPWORDS]


def bm25(query: str, docs: list[list[str]], k1: float = 1.5, b: float = 0.75) -> list[float]:
    """BM25 score of each tokenized doc for the query."""
    if not docs:
        return []
    avg = sum(len(d) for d in docs) / len(docs) or 1.0
    df = Counter(w for d in docs for w in set(d))
    scores = []
    for d in docs:
        tf, s = Counter(d), 0.0
        for w in set(tokenize(query)):
            if w in tf:
                idf = math.log(1 + (len(docs) - df[w] + 0.5) / (df[w] + 0.5))
                s += idf * tf[w] * (k1 + 1) / (tf[w] + k1 * (1 - b + b * len(d) / avg))
        scores.append(s)
    return scores


def exchanges(turns: list[Turn]) -> list[list[Turn]]:
    """Group turns so each exchange ends with a user message; trailing assistant turns form their own group."""
    groups, current = [], []
    for t in turns:
        current.append(t)
        if t.role == "user":
            groups.append(current)
            current = []
    if current:
        groups.append(current)
    return groups


class TranscriptRetrieval(MemoryStrategy):
    method = MemoryMethod.transcript_retrieval

    def __init__(self, turns: Optional[list[Turn]] = None, top_k: int = DEFAULT_TOP_K):
        self.turns: list[Turn] = list(turns or [])
        self.top_k = top_k
        self.context_tokens = 0
        self.retrieved: list[int] = []  # turn indices shown from earlier exchanges

    def _add(self, role: Role, text: str, timestamp: datetime) -> Turn:
        turn = Turn(len(self.turns) + 1, role, text, timestamp)
        self.turns.append(turn)
        return turn

    def add_user_turn(self, text: str, timestamp: datetime) -> Turn:
        return self._add("user", text, timestamp)

    def add_assistant_turn(self, text: str, timestamp: datetime) -> Turn:
        return self._add("assistant", text, timestamp)

    def select(self) -> tuple[list[list[Turn]], list[Turn]]:
        """The chosen earlier exchanges (oldest first) and the latest exchange."""
        groups = exchanges(self.turns)
        latest, earlier = groups[-1], groups[:-1]
        if len(earlier) <= self.top_k:
            return earlier, latest
        docs = [tokenize(" ".join(t.text for t in g)) for g in earlier]
        chosen: list[int] = []
        for query in SECTION_QUERIES.values():  # best match per section first, so no section is left empty
            scores = bm25(query, docs)
            best = max(range(len(docs)), key=lambda i: (scores[i], i))
            if scores[best] > 0 and best not in chosen and len(chosen) < self.top_k:
                chosen.append(best)
        scores = bm25(" ".join(t.text for t in latest), docs)
        for i in sorted(range(len(docs)), key=lambda i: (-scores[i], -i)):  # ties go to newer exchanges
            if len(chosen) >= self.top_k:
                break
            if i not in chosen:
                chosen.append(i)
        return [earlier[i] for i in sorted(chosen)], latest

    def extraction_context(self) -> list[Message]:
        if not self.turns:
            raise ValueError("No turns recorded yet.")
        earlier, latest = self.select()
        self.retrieved = [t.index for g in earlier for t in g]
        shown = "\n".join(t.render() for g in earlier for t in g) or "(none)"
        content = (
            f"{current_date_line(self.turns[-1].timestamp)}\n\n"
            "Earlier messages retrieved as relevant, oldest first. Some messages are not shown. "
            "Later messages override earlier ones.\n"
            f"{shown}\n\n"
            "Latest messages:\n" + "\n".join(t.render() for t in latest)
        )
        self.context_tokens = estimate_tokens(content)
        return [Message(role="user", content=content)]

    def stats(self) -> dict[str, Any]:
        return {"context_tokens": self.context_tokens, "retrieved_turns": self.retrieved,
                "total_turns": len(self.turns)}

    def state(self) -> dict[str, Any]:
        return {"method": self.method.value, "top_k": self.top_k, "turns": [t.to_dict() for t in self.turns]}

    @classmethod
    def load(cls, state: dict[str, Any]) -> TranscriptRetrieval:
        return cls([Turn.from_dict(t) for t in state["turns"]], state.get("top_k", DEFAULT_TOP_K))
