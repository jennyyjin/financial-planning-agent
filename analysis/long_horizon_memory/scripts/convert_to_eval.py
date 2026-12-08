"""Convert the long diary scenarios (examples/scenarios/*.csv) into the eval runner's Scenario format.

Run with the main-branch worktree on PYTHONPATH (src/) so `finagent` is main's version:
    python convert_to_eval.py <scenarios_dir> <out_dir>

Per turn: the message text, a timestamp (01 has none, so one per day is made up), the expected profile
after the turn (replayed by build_expected.py), the expected status, and update probes for every operation
that changes the profile (with the previous value as `stale`, to catch outdated memory).
"""

from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path

SCEN_DIR, OUT = Path(sys.argv[1]), Path(sys.argv[2])
sys.path.insert(0, str(SCEN_DIR))
import build_expected as be  # noqa: E402

from finagent.completeness import find_missing  # noqa: E402
from finagent.eval.checks import item_value, run_probe  # noqa: E402

DROPPED: list[str] = []
from finagent.eval.data import Probe, Scenario, Turn  # noqa: E402
from finagent.schema import FinancialProfile, monthly_amount  # noqa: E402

GENERIC = {"the", "a", "my", "and", "of", "for", "to", "plan", "bill", "payment", "monthly", "net", "pay", "fund",
           "expense", "cost", "new", "old", "job", "income"}
LIST_OF = {"recurring": ("recurring_expenses", "name"), "one_time": ("one_time_expenses", "name"),
           "goal": ("savings_goals", "name"), "debt": ("debts", "name")}
OP_LIST = {"set_recurring": "recurring", "change_recurring": "recurring", "remove_recurring": "recurring",
           "add_one_time": "one_time", "change_one_time": "one_time", "remove_one_time": "one_time",
           "set_goal": "goal", "change_goal": "goal", "remove_goal": "goal",
           "set_debt": "debt", "change_debt": "debt", "remove_debt": "debt"}


def keywords(name: str) -> list[str]:
    words = [w for w in re.findall(r"[a-z0-9]+", name.lower()) if w not in GENERIC and len(w) > 2]
    return words or [name.lower()]


def profile_of(exp: dict, name: str) -> FinancialProfile:
    meta = {"user_id": name, "as_of": exp["as_of"] or "2026-01-01T00:00:00", "profile_version": 1,
            "memory_method": "full_history"}
    return FinancialProfile.model_validate({"meta": meta, **exp["expected_profile"]})


def find(profile: FinancialProfile, section: str, name: str):
    return next((i for i in getattr(profile, section) if i.name == name), None)


def income(p: FinancialProfile) -> float:
    return round(sum(monthly_amount(i) or 0 for i in p.income), 2)


def probes_for(op: str, row: dict, before: FinancialProfile, after: FinancialProfile) -> list[Probe]:
    item = row["item"].strip()
    out = []
    if op in ("set_income", "scale_income", "remove_income"):
        if income(before) != income(after):
            out.append(Probe(kind="scalar", path="derived.income_monthly", expected=income(after),
                             stale=income(before) if before.income else None, note=f"{op} {item}"))
    elif op in OP_LIST:
        section, _ = LIST_OF[OP_LIST[op]]
        kw = keywords(item)
        if op.startswith("remove_"):
            out.append(Probe(kind="item_absent", in_list=section, match=kw, note=f"{op} {item}"))
        else:
            new, old = find(after, section, item), find(before, section, item)
            if new is not None:
                v = item_value(new, section)
                s = item_value(old, section) if old is not None else None
                if s is not None and abs(s - v) < 0.01:
                    s = None
                out.append(Probe(kind="item_amount", in_list=section, match=kw, expected=round(v, 2),
                                 stale=None if s is None else round(s, 2), note=f"{op} {item}"))
    elif op == "set_retirement":
        for k in json.loads(row["fields"] or "{}"):
            nv, ov = getattr(after.retirement, k, None), getattr(before.retirement, k, None)
            if nv is not None and nv != ov:
                out.append(Probe(kind="scalar", path=f"retirement.{k}", expected=nv, stale=ov, note=f"{op} {k}"))
    elif op == "set_savings_balance":
        nv, ov = after.current_savings_balance, before.current_savings_balance
        if nv != ov:
            out.append(Probe(kind="scalar", path="current_savings_balance", expected=nv, stale=ov, note=op))
    elif op == "set_savings_target":
        nv = getattr(after.overall_savings_target, "value", None)
        ov = getattr(before.overall_savings_target, "value", None)
        if nv != ov:
            out.append(Probe(kind="scalar", path="overall_savings_target.value", expected=nv, stale=ov, note=op))
    return out


def convert(path: Path) -> Scenario:
    rows = be.load_rows(path)
    name = path.stem
    by_turn: dict[int, list[dict]] = {}
    for r in rows:
        by_turn.setdefault(int(r["turn"]), []).append(r)
    start = datetime(2026, 9, 1, 9, 0)
    prev = profile_of(be.expected(rows, name, 0), name)
    turns = []
    for t, group in by_turn.items():
        exp = be.expected(rows, name, t)
        ts = (group[0].get("timestamp") or "").strip()
        ts = datetime.fromisoformat(ts) if ts else start + timedelta(days=t - 1)
        exp["as_of"] = exp["as_of"] or ts.isoformat()
        prof = profile_of(exp, name)
        ops = [r["operation"].strip() for r in group]
        missing_fields = [json.loads(r["fields"] or "{}").get("missing", "amount") for r in group if r["operation"] == "clarify"]
        incomplete = bool(find_missing(prof))
        status = "needs_clarification" if missing_fields or incomplete else "ready"
        probes = [p for r, op in zip(group, ops) for p in probes_for(op, r, prev, prof)]
        # Keep only probes that pass on this turn's expected profile and fail on the one before
        # (a keyword that also matches another item makes a probe meaningless).
        good = [p for p in probes if run_probe(prof, p).passed and not run_probe(prev, p).passed]
        DROPPED.extend(f"{name} turn {t}: {p.note}" for p in probes if p not in good)
        probes = good
        real = [o for o in ops if o != "none"]
        event = real[0] if len(set(real)) == 1 else ("multi" if real else "none")
        turns.append(Turn(timestamp=ts, text=group[0]["input"].strip(), event=event, expected_status=status,
                          expected_missing=missing_fields,
                          expected_profile=prof.model_dump(mode="json"), probes=probes))
        prev = prof
    return Scenario(id=f"long-{name}", source="handwritten", archetype=f"long_{name.split('_', 1)[1]}",
                    tags=["long"], description=f"Long diary scenario {name} ({len(turns)} turns)", turns=turns)


OUT.mkdir(parents=True, exist_ok=True)
for csv_path in sorted(SCEN_DIR.glob("*.csv")):
    s = convert(csv_path)
    (OUT / f"{s.id}.json").write_text(s.model_dump_json(indent=1))
    n_clar = sum(t.expected_status == "needs_clarification" for t in s.turns)
    print(f"{s.id}: {len(s.turns)} turns, {sum(len(t.probes) for t in s.turns)} probes, "
          f"{n_clar} needs_clarification")
print(f"dropped {len(DROPPED)} ambiguous probes:", *DROPPED, sep="\n  ")
