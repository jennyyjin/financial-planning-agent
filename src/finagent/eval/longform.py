"""Turn the hand-written long conversations (examples/scenarios/*.csv) into eval scenarios.

The CSVs hold one message per turn plus the operation it should cause. `build_expected.py`, next to
them, replays the operations, so we use it to get the correct profile after every turn. Each turn that
changes the profile gets a probe for what changed (the same probe kinds the synthetic episodes use),
with the value from before the change as `stale`.

    python -m finagent.eval.longform                 # examples/scenarios/*.csv -> eval/scenarios-longform/
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional

from finagent.eval.checks import income_monthly, item_value
from finagent.eval.data import Probe, Scenario, Turn
from finagent.schema import FinancialProfile

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / "examples" / "scenarios"
OUT = ROOT / "eval" / "scenarios-longform"
NO_TIMESTAMP_START = datetime(2026, 9, 1, 9, 0)  # for a CSV without timestamps: one message a day from here

# Words too generic to pick an item out of an extracted profile ("Car insurance" vs "Renters insurance").
GENERIC = {"the", "and", "for", "my", "of", "a", "plan", "bill", "bills", "fee", "fees", "payment", "monthly",
           "fund", "account", "insurance", "membership", "subscription", "new", "old", "job", "salary", "pay",
           "trip", "goal", "savings"}
LISTS = {"recurring": "recurring_expenses", "one_time": "one_time_expenses", "goal": "savings_goals", "debt": "debts"}


def _builder():
    spec = importlib.util.spec_from_file_location("build_expected", SRC / "build_expected.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def keywords(name: str) -> list[str]:
    """Distinctive lower-case words of an item name: 'Rent (Seattle apartment)' -> ['rent']."""
    head = re.split(r"\(| - |,", name)[0]
    words = [w for w in re.findall(r"[a-z0-9']+", head.lower()) if len(w) >= 3 and w not in GENERIC]
    return words or [name.lower()]


def _profile(exp: dict, ts: datetime, name: str) -> FinancialProfile:
    meta = {"user_id": f"u_{name}", "as_of": ts.isoformat(), "profile_version": 1, "memory_method": "full_history"}
    return FinancialProfile.model_validate({"meta": meta, **exp["expected_profile"]})


def _find(profile: FinancialProfile, in_list: str, name: str):
    return next((i for i in getattr(profile, in_list) if (getattr(i, "name", None) or "") == name), None)


def _probe(op: str, item: str, before: FinancialProfile, after: FinancialProfile) -> Optional[Probe]:
    """What this operation should have changed, checked the way the synthetic episodes check it."""
    if op in ("set_income", "scale_income", "remove_income"):
        return Probe(kind="scalar", path="derived.income_monthly", expected=round(income_monthly(after), 2),
                     stale=round(income_monthly(before), 2), note=f"{op} {item}")
    if op == "set_savings_balance":
        return Probe(kind="scalar", path="current_savings_balance", expected=after.current_savings_balance,
                     stale=before.current_savings_balance, note=op)
    if op == "set_retirement" and after.retirement is not None and after.retirement.monthly_contribution is not None:
        old = before.retirement.monthly_contribution if before.retirement else None
        if old != after.retirement.monthly_contribution:
            return Probe(kind="scalar", path="retirement.monthly_contribution",
                         expected=after.retirement.monthly_contribution, stale=old, note=op)
        return None
    kind = next((k for k in LISTS if op.endswith("_" + k)), None)
    if kind is None:
        return None  # one-off spending, savings targets, clarify, none
    in_list, match = LISTS[kind], keywords(item)
    if op.startswith("remove_"):
        old = _find(before, in_list, item)
        if any(any(k in (getattr(i, "name", None) or "").lower() for k in match) for i in getattr(after, in_list)):
            return None  # a remaining item has the same words (old rent removed, new rent added): can't tell apart
        return Probe(kind="item_absent", in_list=in_list, match=match,
                     stale=item_value(old, in_list) if old is not None else None, note=f"{op} {item}")
    new, old = _find(after, in_list, item), _find(before, in_list, item)
    if new is None:
        return None
    expected = item_value(new, in_list)
    stale = item_value(old, in_list) if old is not None else None
    if expected is None:
        return Probe(kind="item_present", in_list=in_list, match=match, note=f"{op} {item}")
    if stale is not None and abs(stale - expected) < 0.005:
        stale = None  # e.g. a goal whose deadline moved: the amount didn't change
    return Probe(kind="item_amount", in_list=in_list, match=match, expected=round(expected, 2),
                 stale=None if stale is None else round(stale, 2), note=f"{op} {item}")


def _event(ops: list[tuple[str, str, dict]]) -> str:
    """A label for the turn, for the by-event table: the first operation that changes the profile."""
    for op, item, fields in ops:
        if op in ("none", "add_expense", "clarify"):
            continue
        if op == "set_income" and fields.get("replaces"):
            return "new_job"
        if op == "change_recurring" and re.match(r"rent\b", item.lower()):
            return "rent_change"
        return op
    return ops[0][0] if ops else "none"


def convert(path: Path) -> Scenario:
    b = _builder()
    rows = b.load_rows(path)
    name = path.stem
    by_turn: dict[int, list[dict]] = {}
    for r in rows:
        by_turn.setdefault(int(r["turn"]), []).append(r)
    turns, prev = [], None
    for t in sorted(by_turn):
        group = by_turn[t]
        ts_text = (group[0].get("timestamp") or "").strip()
        ts = datetime.fromisoformat(ts_text) if ts_text else NO_TIMESTAMP_START + timedelta(days=t - 1)
        exp = b.expected(rows, name, upto=t)
        after = _profile(exp, ts, name)
        before = prev if prev is not None else _profile(b.expected(rows, name, upto=0), ts, name)
        ops = [(r["operation"].strip(), (r.get("item") or "").strip(),
                json.loads(r["fields"]) if (r.get("fields") or "").strip() else {}) for r in group]
        probes = [p for op, item, _ in ops if (p := _probe(op, item, before, after)) is not None]
        turns.append(Turn(
            timestamp=ts, text=group[0]["input"].strip(), event=_event(ops),
            # Every turn is graded as ready: the person never states some fields (an APR, say), and
            # follow-up questions aren't graded here. The plan is built from the last turn's profile.
            expected_status="ready",
            expected_missing=[],  # clarification questions aren't graded on these conversations
            expected_profile=after.model_dump(mode="json"), probes=probes,
        ))
        prev = after
    return Scenario(id=f"long-{name}", source="handwritten", archetype="longform", tags=["longform"],
                    description=f"Hand-written long conversation {path.name} ({len(turns)} turns).", turns=turns)


def main(argv: Optional[list[str]] = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("files", nargs="*", type=Path, help="CSVs (default: every examples/scenarios/*.csv)")
    p.add_argument("--out", type=Path, default=OUT)
    a = p.parse_args(argv)
    a.out.mkdir(parents=True, exist_ok=True)
    for f in a.files or sorted(SRC.glob("*.csv")):
        s = convert(f)
        n_probes = sum(len(t.probes) for t in s.turns)
        (a.out / f"{s.id}.json").write_text(s.model_dump_json(indent=1))
        print(f"{s.id}: {len(s.turns)} turns, {n_probes} probes, "
              f"{sum(t.expected_status == 'ready' for t in s.turns)} ready turns")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
