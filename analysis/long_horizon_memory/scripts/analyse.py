"""Analyse a long-scenario run: grade every turn's raw profile, not only the turns expected to be "ready".

    python analyse.py <scenarios_dir> <run_dir>      -> <run_dir>/analysis.json and a printed summary
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path
from statistics import mean

from finagent.eval.checks import compare_plans, compare_profiles, item_value, match_items, plan_facts, run_probe, _name
from finagent.eval.data import load_scenarios
from finagent.output import generate_plan
from finagent.eval.run import GENERATED_AT
from finagent.schema import FinancialProfile

SCEN, RUN = Path(sys.argv[1]), Path(sys.argv[2])
METHODS = ["full_history", "rolling_summary", "transcript_retrieval", "structured_temporal"]
LISTS = ("income", "recurring_expenses", "one_time_expenses", "savings_goals", "debts")

scenarios = {s.id: s for s in load_scenarios(SCEN)}
out = {"cases": {}, "probes": [], "turns": []}


def pct(x):
    return "-" if x is None else f"{100 * x:.1f}%"


def avg(xs):
    xs = [x for x in xs if x is not None]
    return mean(xs) if xs else None


for path in sorted((RUN / "raw").glob("*.json")):
    sid, method = path.stem.split("__")
    s = scenarios[sid]
    raw = json.loads(path.read_text())
    if len(raw) < len(s.turns):
        print(f"skip {path.stem}: {len(raw)}/{len(s.turns)} turns")
        continue
    last = None
    case = {"errors": 0, "status_ok": 0, "clarify_turns": 0, "clarify_asked": 0, "false_clarify": 0,
            "tokens": 0, "seconds": 0.0, "f1": [], "context_tokens": []}
    for t, (turn, r) in enumerate(zip(s.turns, raw), 1):
        if r["status"] == "error":
            case["errors"] += 1
            prof = last
        else:
            prof = FinancialProfile.model_validate(r["profile"])
            last = prof
            case["tokens"] += r["usage_totals"]["prompt_tokens"] + r["usage_totals"]["completion_tokens"]
            case["context_tokens"].append(r["memory_stats"].get("context_tokens"))
        case["seconds"] += r.get("seconds", 0)
        case["status_ok"] += r["status"] == turn.expected_status
        is_clarify = turn.event == "clarify" or (turn.event == "multi" and turn.expected_missing)
        if is_clarify:
            case["clarify_turns"] += 1
            case["clarify_asked"] += r["status"] == "needs_clarification"
        if turn.expected_status == "ready" and r["status"] == "needs_clarification":
            case["false_clarify"] += 1
        truth = turn.profile()
        cmp = compare_profiles(prof, truth) if prof is not None else None
        case["f1"].append(cmp["item_f1"] if cmp else 0.0)
        out["turns"].append({"case": path.stem, "turn": t, "event": turn.event, "status": r["status"],
                             "expected_status": turn.expected_status,
                             **({k: cmp[k] for k in ("item_f1", "item_precision", "item_recall", "amount_acc",
                                                     "label_acc", "income_rel_error")} if cmp else {})})
        for pr in turn.probes:
            res = run_probe(prof, pr) if prof is not None else None
            out["probes"].append({"case": path.stem, "scenario": sid, "method": method, "turn": t,
                                  "op": pr.note.split(" ")[0], "note": pr.note, "passed": bool(res and res.passed),
                                  "stale": bool(res and res.stale), "actual": res.actual if res else None,
                                  "expected": pr.expected, "stale_value": pr.stale})
        # Do the probes from earlier turns still hold now? (later forgetting) — only for the final turn.
    final_truth, final = s.turns[-1].profile(), last
    fc = compare_profiles(final, final_truth)
    # Probe persistence: re-run every probe on the final profile if its item/value was not changed later.
    later_changed = set()
    persist = []
    for t in range(len(s.turns), 0, -1):
        for pr in s.turns[t - 1].probes:
            key = (pr.kind, pr.in_list, tuple(pr.match), pr.path)
            if key in later_changed:
                continue
            later_changed.add(key)
            if run_probe(final_truth, pr).passed:  # still true at the end
                persist.append({"turn": t, "note": pr.note, "passed": run_probe(final, pr).passed,
                                "age": len(s.turns) - t})
    # Extra items at the end, with the truth names they don't match.
    extras = {}
    for lst in LISTS:
        p_items, t_items = getattr(final, lst), getattr(final_truth, lst)
        pairs = match_items(p_items, t_items, lst)
        used = {i for i, _ in pairs}
        extras[lst] = [f"{_name(p)} ({item_value(p, lst)})" for i, p in enumerate(p_items) if i not in used]
    plan_pred = generate_plan(final, generated_at=GENERATED_AT)
    plan_true = generate_plan(final_truth, generated_at=GENERATED_AT)
    e2e = compare_plans(plan_facts(plan_pred), plan_facts(plan_true))
    case.update({
        "scenario": sid, "method": method, "turns": len(s.turns),
        "status_acc": case["status_ok"] / len(s.turns),
        "mean_f1": avg(case["f1"]), "final": {k: fc[k] for k in ("item_f1", "item_precision", "item_recall",
                                                                 "amount_acc", "label_acc", "scalar_acc",
                                                                 "income_rel_error", "exact")},
        "final_errors": fc["errors"], "extras": extras,
        "persist_rate": avg([p["passed"] for p in persist]), "persist": persist,
        "e2e_pass": avg([c.passed for c in e2e.checks if c.passed is not None]),
        "e2e_failed": [f"{c.id}: expected {c.expected}, got {c.actual}" for c in e2e.checks if c.passed is False],
        "max_context_tokens": max([c for c in case["context_tokens"] if c] or [0]),
    })
    del case["context_tokens"]
    out["cases"][path.stem] = case

(RUN / "analysis.json").write_text(json.dumps(out, indent=1, default=str))

# ---------- printed summary ----------
cases = out["cases"].values()
by_m = defaultdict(list)
for c in cases:
    by_m[c["method"]].append(c)
methods = [m for m in METHODS if m in by_m]
probes_by_m = defaultdict(list)
for p in out["probes"]:
    probes_by_m[p["method"]].append(p)


def row(label, fn):
    print(f"| {label} | " + " | ".join(fn(m) for m in methods) + " |")


print("| Metric | " + " | ".join(methods) + " |")
print("|---|" + "---|" * len(methods))
row("Cases", lambda m: str(len(by_m[m])))
row("Turns with extraction errors", lambda m: str(sum(c["errors"] for c in by_m[m])))
row("Status correct (all turns)", lambda m: pct(avg([c["status_acc"] for c in by_m[m]])))
row("Clarify turns asked", lambda m: f"{sum(c['clarify_asked'] for c in by_m[m])}/{sum(c['clarify_turns'] for c in by_m[m])}")
row("Asked when it shouldn't (turns)", lambda m: str(sum(c["false_clarify"] for c in by_m[m])))
row("Mean item F1 over all turns", lambda m: pct(avg([c["mean_f1"] for c in by_m[m]])))
row("Final item F1", lambda m: pct(avg([c["final"]["item_f1"] for c in by_m[m]])))
row("Final precision", lambda m: pct(avg([c["final"]["item_precision"] for c in by_m[m]])))
row("Final recall", lambda m: pct(avg([c["final"]["item_recall"] for c in by_m[m]])))
row("Final amount accuracy", lambda m: pct(avg([c["final"]["amount_acc"] for c in by_m[m]])))
row("Final need/want accuracy", lambda m: pct(avg([c["final"]["label_acc"] for c in by_m[m]])))
row("Final scalar accuracy", lambda m: pct(avg([c["final"]["scalar_acc"] for c in by_m[m]])))
row("Final exact profiles", lambda m: f"{sum(c['final']['exact'] for c in by_m[m])}/{len(by_m[m])}")
row("Update probes passed (at the turn)", lambda m: pct(avg([p["passed"] for p in probes_by_m[m]])))
row("Stale value at the turn", lambda m: pct(avg([p["stale"] for p in probes_by_m[m]])))
row("Updates still right at the end", lambda m: pct(avg([c["persist_rate"] for c in by_m[m]])))
row("Plan checks matching the true plan", lambda m: pct(avg([c["e2e_pass"] for c in by_m[m]])))
row("Tokens per case (k)", lambda m: f"{avg([c['tokens'] for c in by_m[m]]) / 1000:.0f}")
row("Max context tokens", lambda m: f"{max(c['max_context_tokens'] for c in by_m[m]):,}")

print("\nFinal item F1 by scenario")
print("| Scenario | " + " | ".join(methods) + " |")
print("|---|" + "---|" * len(methods))
for sid in sorted(scenarios):
    cells = []
    for m in methods:
        c = out["cases"].get(f"{sid}__{m}")
        cells.append("-" if c is None else f"{pct(c['final']['item_f1'])} ({len(c['final_errors'])} err)")
    print(f"| {sid} | " + " | ".join(cells) + " |")

print("\nProbes by operation (passed / stale)")
ops = sorted({p["op"] for p in out["probes"]})
print("| Op | n | " + " | ".join(methods) + " |")
print("|---|---|" + "---|" * len(methods))
for op in ops:
    cells = []
    for m in methods:
        ps = [p for p in probes_by_m[m] if p["op"] == op]
        cells.append(f"{pct(avg([p['passed'] for p in ps]))} / {pct(avg([p['stale'] for p in ps]))}")
    n = len([p for p in out["probes"] if p["op"] == op and p["method"] == methods[0]])
    print(f"| {op} | {n} | " + " | ".join(cells) + " |")
