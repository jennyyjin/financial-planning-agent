"""Removals need evidence: keep a settled item the latest message doesn't touch.

The extractor rebuilds the whole profile every turn. On a long conversation it sometimes drops an item for
one turn (the rent, the phone bill) although nothing about it changed. This check runs after extraction:
an item that was in the last two profiles and is missing now is put back, unless

- the latest message mentions it (one of the distinctive words in its name, e.g. "hulu" or "granite"),
- a new item in the same section shares such a word (the extractor renamed it), or
- it is a one-time cost whose date has passed.

Income is never restored: job changes are often described without naming the old job ("I got laid off").
An item seen in only one earlier profile isn't restored either, so a one-off mistake isn't locked in.

Set FINAGENT_REMOVAL_GUARD=0 to turn it off (for ablations).
"""

from __future__ import annotations

import os
import re
from datetime import date


from finagent.schema import FinancialProfile

GUARDED = {"recurring_expenses": "name", "one_time_expenses": "name", "savings_goals": "name", "debts": "name"}
GENERIC = frozenset(
    "the and for with from your our their plan bill bills fee fees payment payments monthly month weekly fund "
    "account membership subscription new old other cost costs expense expenses misc".split()
)


def enabled() -> bool:
    return os.environ.get("FINAGENT_REMOVAL_GUARD", "1").strip().lower() not in ("0", "false", "off", "no")


def _key(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (name or "").lower()).strip()


def words(name: str) -> set[str]:
    """Distinctive words of an item name: 'Climbing gym membership (Granite Room)' -> climbing, gym, granite, room."""
    return {w for w in _key(name).split() if len(w) >= 3 and w not in GENERIC}


def _mentioned(name: str, text_words: set[str]) -> bool:
    # A word counts if it, or its singular/plural form, is in the message ("vet bill" vs "the vet").
    for w in words(name):
        if w in text_words or w.rstrip("s") in text_words or w + "s" in text_words:
            return True
    return False


def _due(item, as_of: date) -> bool:
    when = getattr(item, "expected_date", None)
    return when is not None and when < as_of


def restore_unmentioned(
    profile: FinancialProfile,
    previous: list[FinancialProfile],
    latest_text: str,
) -> tuple[FinancialProfile, list[str]]:
    """`profile` with settled items put back (see the module docstring), and the names put back.

    `previous` holds the earlier profiles, newest first; only the first two are used.
    """
    if len(previous) < 2:
        return profile, []
    last, before = previous[0], previous[1]
    text_words = set(_key(latest_text).split())
    as_of = profile.meta.as_of.date()
    restored: list[str] = []
    updates = {}
    for section, field in GUARDED.items():
        now = list(getattr(profile, section))
        now_keys = {_key(getattr(i, field)) for i in now}
        now_words = set().union(*(words(getattr(i, field)) for i in now)) if now else set()
        before_keys = {_key(getattr(i, field)) for i in getattr(before, section)}
        added = False
        for item in getattr(last, section):
            name = getattr(item, field)
            k = _key(name)
            if k in now_keys or k not in before_keys:
                continue  # still there, or not settled yet
            if _mentioned(name, text_words) or words(name) & now_words or _due(item, as_of):
                continue  # the message is about it, it was renamed, or it's done
            now.append(item)
            now_keys.add(k)
            restored.append(f"{section}:{name}")
            added = True
        if added:
            updates[section] = now
    if not updates:
        return profile, []
    return profile.model_copy(update=updates), restored


def apply(profile: FinancialProfile, previous: list[FinancialProfile], latest_text: str,
          ) -> tuple[FinancialProfile, list[str]]:
    """`restore_unmentioned` if the guard is on, else the profile unchanged."""
    if not enabled():
        return profile, []
    return restore_unmentioned(profile, previous, latest_text)


def last_profiles(store, user_id: str, method, versions: list[int], n: int = 2) -> list[FinancialProfile]:
    """The newest `n` stored profiles, newest first."""
    out: list[FinancialProfile] = []
    for v in reversed(versions[-n:]):
        out.append(store.load_profile(user_id, method, v))
    return out


__all__ = ["apply", "enabled", "last_profiles", "restore_unmentioned", "words"]
