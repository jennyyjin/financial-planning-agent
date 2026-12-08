"""Per-turn repair and replanning metrics for the long-horizon memory study.

    python metrics.py <scenarios_dir> <run_dir> <csv_dir> <out_dir>

Definitions (all computed against the replayed ground truth after every turn):

Repair      One edit the user would have to make so the agent's profile matches the truth:
            a missing item, a spurious item, a wrong amount, a wrong need/want label, or a wrong
            scalar (savings balance, retirement fields, savings target). Items are paired with
            `finagent.eval.checks.match_items`. A spurious item is keyed by its rounded value, so
            renaming it does not count as a new error.
Outstanding repairs(t)  number of repairs needed after turn t.
Repair event            a repair present after turn t that was not present after turn t-1
                        (the agent broke or failed to update something at this turn).
Replan      The deterministic planner's output changes between turns t-1 and t: any check in
            `compare_plans` (income, need/want/savings totals of the three budgets, feasibility,
            goal and retirement verdicts, recommended budget, overall status) differs.
Spurious replan   the agent's plan changes but the true plan does not.
Missed replan     the true plan changes but the agent's plan does not.
Decision flip     the recommended budget or overall status changes (a subset of replans).
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

from finagent.diff import diff_profiles
from finagent.eval.checks import compare_plans, item_value, match_items, plan_facts
from finagent.eval.data import load_scenarios
from finagent.eval.run import GENERATED_AT
from finagent.output import generate_plan
from finagent.schema import FinancialProfile

LISTS = ("income", "recurring_expenses", "one_time_expenses", "savings_goals", "debts")
SCALARS = ("current_savings_balance", "retirement.current_age", "retirement.target_retirement_age",
           "retirement.current_balance", "retirement.monthly_contribution", "retirement.target",
           "overall_savings_target.value")


def rel_close(a, b, tol=0.01):
    if a is None or b is None:
        return a is None and b is None
    return abs(a - b) <= tol * max(abs(b), 1.0)


def get(obj, dotted):
    for part in dotted.split("."):
        obj = getattr(obj, part, None) if obj is not None else None
    return obj


def repair_keys(pred: FinancialProfile, truth: FinancialProfile, one_off: set) -> dict[tuple, str]:
    """Repair key -> repair type."""
    keys = {}
    for lst in LISTS:
        p, t = getattr(pred, lst), getattr(truth, lst)
        pairs = match_items(p, t, lst)
        mp, mt = {i for i, _ in pairs}, {j for _, j in pairs}
        for i, j in pairs:
            if not rel_close(item_value(p[i], lst), item_value(t[j], lst)):
                keys[("amount", lst, t[j].model_dump().get("name") or t[j].model_dump().get("source"))] = "wrong amount"
            if lst == "recurring_expenses" and p[i].need_or_want != t[j].need_or_want:
                keys[("label", t[j].name)] = "wrong need/want label"
        for j, it in enumerate(t):
            if j not in mt:
                keys[("missing", lst, getattr(it, "name", None) or it.source)] = "dropped or missed item"
        for i, it in enumerate(p):
            if i not in mp:
                v = item_value(it, lst)
                kind = "one-off purchase stored" if v is not None and round(v, 2) in one_off else "spurious item"
                keys[("extra", lst, None if v is None else round(v))] = kind
    for s in SCALARS:
        if not rel_close(get(pred, s), get(truth, s)):
            keys[("scalar", s)] = "wrong scalar"
    return keys


def one_off_amounts(csv_dir: Path, sid: str) -> set:
    rows = list(csv.DictReader(open(csv_dir / f"{sid.removeprefix('long-')}.csv")))
    return {round(float(r["value"]), 2) for r in rows if r["operation"] == "add_expense" and r["value"]}


def facts(profile: FinancialProfile) -> dict:
    return plan_facts(generate_plan(profile, generated_at=GENERATED_AT))


def changed(a: dict, b: dict) -> bool:
    return any(c.passed is False for c in compare_plans(a, b).checks)


def flip(a: dict, b: dict) -> bool:
    return a["recommended"] != b["recommended"] or a["status"] != b["status"]


def main() -> None:
    SCEN, RUN, CSV_DIR, OUT = map(Path, sys.argv[1:5])
    OUT.mkdir(parents=True, exist_ok=True)
    scenarios = {s.id: s for s in load_scenarios(SCEN)}
    truth_cache = {}
    rows = []
    for path in sorted((RUN / "raw").glob("*.json")):
        sid, method = path.stem.split("__")
        s = scenarios[sid]
        raw = json.loads(path.read_text())
        if len(raw) < len(s.turns):
            print(f"skip {path.stem}: {len(raw)}/{len(s.turns)} turns", file=sys.stderr)
            continue
        one_off = one_off_amounts(CSV_DIR, sid)
        if sid not in truth_cache:
            tp = [t.profile() for t in s.turns]
            truth_cache[sid] = (tp, [facts(p) for p in tp])
        t_prof, t_facts = truth_cache[sid]
        empty = FinancialProfile.model_validate({"meta": s.turns[0].expected_profile["meta"]})
        prev_p, prev_f, prev_keys = empty, facts(empty), {}
        n = len(s.turns)
        for t, (turn, r) in enumerate(zip(s.turns, raw), 1):
            err = r["status"] == "error"
            p = prev_p if err else FinancialProfile.model_validate(r["profile"])
            f = facts(p)
            keys = repair_keys(p, t_prof[t - 1], one_off)
            new = {k: v for k, v in keys.items() if k not in prev_keys}
            tf_prev = t_facts[t - 2] if t > 1 else facts(empty)
            pred_plan_changed, truth_plan_changed = changed(f, prev_f), changed(t_facts[t - 1], tf_prev)
            truth_prof_prev = t_prof[t - 2] if t > 1 else empty
            u = r.get("usage_totals") or {}
            row = {
                "scenario": sid, "method": method, "turn": t, "n_turns": n, "pos": (t - 0.5) / n, "event": turn.event,
                "extraction_error": int(err), "status": r["status"], "expected_status": turn.expected_status,
                "unneeded_question": int(r["status"] == "needs_clarification" and turn.expected_status == "ready"),
                "outstanding": len(keys), "repair_events": len(new), "repairs_resolved": len(set(prev_keys) - set(keys)),
                "pred_profile_changed": int(not diff_profiles(prev_p, p).is_empty),
                "truth_profile_changed": int(not diff_profiles(truth_prof_prev, t_prof[t - 1]).is_empty),
                "pred_plan_changed": int(pred_plan_changed), "truth_plan_changed": int(truth_plan_changed),
                "spurious_replan": int(pred_plan_changed and not truth_plan_changed),
                "missed_replan": int(truth_plan_changed and not pred_plan_changed),
                "decision_flip": int(flip(f, prev_f)), "truth_decision_flip": int(flip(t_facts[t - 1], tf_prev)),
                "plan_errors": sum(c.passed is False for c in compare_plans(f, t_facts[t - 1]).checks),
                "plan_checks": sum(c.passed is not None for c in compare_plans(f, t_facts[t - 1]).checks),
                "prompt_tokens": u.get("prompt_tokens", 0), "completion_tokens": u.get("completion_tokens", 0),
                "llm_calls": u.get("calls", 0), "context_tokens": (r.get("memory_stats") or {}).get("context_tokens"),
                "seconds": r.get("seconds"),
            }
            for kind in ("dropped or missed item", "one-off purchase stored", "spurious item", "wrong amount",
                         "wrong need/want label", "wrong scalar"):
                row[f"new:{kind}"] = sum(v == kind for v in new.values())
                row[f"out:{kind}"] = sum(v == kind for v in keys.values())
            rows.append(row)
            prev_p, prev_f, prev_keys = p, f, keys
        print(f"{path.stem}: {n} turns", file=sys.stderr)

    with open(OUT / "turns.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} turn rows -> {OUT / 'turns.csv'}")


if __name__ == "__main__":
    main()
