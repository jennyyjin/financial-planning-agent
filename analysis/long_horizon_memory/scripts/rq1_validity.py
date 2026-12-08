"""RQ1: how does the memory representation affect whether plans stay valid as facts change?

Replays the saved per-turn profiles of the long run through the deterministic planner (no LLM calls) and grades each
plan against the true plan with `compare_plans`, at three levels of strictness:

  strict     every check passes (income, every budget's need/want/savings within 2%, feasibility, goal and
             retirement verdicts, recommended budget, overall status). This is `plan_invalid` in the RQ2 replay.
  decision   every *decision* is right: feasibility of each budget, every goal verdict, every retirement verdict,
             the recommended budget and the overall status. Dollar amounts may be off.
  headline   the recommended budget and the overall status are right (what the user is told to do).

Each is reported over all turns and over *change turns* (the true plan changed at that turn), which is the
"as facts change" part of RQ1. Also reported:

  infeasibility detection   the current budget carries no feasibility flag, so "infeasible" is the planner's
                            `at_risk` status (cash runs out or retirement is unreachable). On turns where the true
                            plan is at risk, the share where the agent's plan also says so (recall), and the
                            false-alarm rate on the other turns.
  stale updates             of the update probes that have a previous value, the share where the profile still holds
                            the old value at the update turn, and the share applied correctly.

Statistics: mean over scenarios with 95% bootstrap CI; exact Wilcoxon signed-rank against structured temporal over
the 10 paired scenarios; Friedman test across the four methods (chi-square approximation, 3 df).

Usage (main's src/ on PYTHONPATH):
    python rq1_validity.py SCENARIO_DIR RUN_DIR ANALYSIS_JSON OUT_DIR
"""
from __future__ import annotations

import csv
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from finagent.eval.checks import compare_plans  # noqa: E402
from finagent.eval.data import load_scenarios  # noqa: E402
from finagent.schema import FinancialProfile  # noqa: E402
from metrics import changed, facts  # noqa: E402
from replay_dependency_check import METHODS, boot_ci, wilcoxon_exact  # noqa: E402

REF = "structured_temporal"
AMOUNT_SUFFIXES = (".need", ".want", ".savings")


def is_decision(name: str) -> bool:
    return name != "e2e.income" and not name.endswith(AMOUNT_SUFFIXES)


def grade(pred: dict, truth: dict) -> dict:
    checks = [c for c in compare_plans(pred, truth).checks if c.passed is not None]
    ok = lambda cs: int(all(c.passed for c in cs))
    return {
        "valid_strict": ok(checks),
        "valid_decision": ok([c for c in checks if is_decision(c.id)]),
        "valid_headline": ok([c for c in checks if c.id in ("e2e.recommended", "e2e.status")]),
    }


def friedman_p(mat: list[list[float]]) -> float:
    """Friedman test, rows = scenarios, columns = methods; chi-square approximation (k-1 df, k = 4 here)."""
    n, k = len(mat), len(mat[0])
    rank_sums = [0.0] * k
    for row in mat:
        order = sorted(range(k), key=lambda j: row[j])
        ranks = [0.0] * k
        i = 0
        while i < k:
            j = i
            while j + 1 < k and abs(row[order[j + 1]] - row[order[i]]) < 1e-12:
                j += 1
            for t in range(i, j + 1):
                ranks[order[t]] = (i + j) / 2 + 1
            i = j + 1
        rank_sums = [a + b for a, b in zip(rank_sums, ranks)]
    chi2 = 12 / (n * k * (k + 1)) * sum(r * r for r in rank_sums) - 3 * n * (k + 1)
    if k != 4:
        raise ValueError("chi-square survival function implemented for 3 df only")
    x = max(chi2, 0.0)
    return math.erfc(math.sqrt(x / 2)) + math.sqrt(2 * x / math.pi) * math.exp(-x / 2)


def main() -> None:
    scen_dir, run_dir, analysis_json, out = map(Path, sys.argv[1:5])
    out.mkdir(parents=True, exist_ok=True)
    scenarios = {s.id: s for s in load_scenarios(scen_dir)}

    rows = []
    truth_cache = {}
    for path in sorted((run_dir / "raw").glob("*.json")):
        sid, method = path.stem.split("__")
        s = scenarios[sid]
        raw = json.loads(path.read_text())
        if len(raw) < len(s.turns):
            print(f"skip {path.stem}: {len(raw)}/{len(s.turns)} turns", file=sys.stderr)
            continue
        empty = FinancialProfile.model_validate({"meta": s.turns[0].expected_profile["meta"]})
        if sid not in truth_cache:
            truth_cache[sid] = [facts(t.profile()) for t in s.turns]
        t_facts = truth_cache[sid]
        prev_p = empty
        for t, r in enumerate(raw[: len(s.turns)], 1):
            p = prev_p if r["status"] == "error" else FinancialProfile.model_validate(r["profile"])
            f, tf = facts(p), t_facts[t - 1]
            tf_prev = t_facts[t - 2] if t > 1 else facts(empty)
            rows.append({
                "scenario": sid, "method": method, "turn": t,
                "truth_plan_changed": int(changed(tf, tf_prev)),
                "truth_at_risk": int(tf["status"] == "at_risk"),
                "pred_at_risk": int(f["status"] == "at_risk"),
                **grade(f, tf),
            })
            prev_p = p
        print(f"{path.stem}: graded", file=sys.stderr)

    with open(out / "turns_validity.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    by = defaultdict(list)
    for r in rows:
        by[(r["scenario"], r["method"])].append(r)

    probes = defaultdict(list)
    for p in json.loads(analysis_json.read_text())["probes"]:
        if p.get("stale_value") is not None:
            probes[(p["scenario"], p["method"])].append(p)

    def rate(rs, key, cond=lambda r: True):
        sel = [r[key] for r in rs if cond(r)]
        return 100 * sum(sel) / len(sel) if sel else None

    change = lambda r: r["truth_plan_changed"] == 1
    metrics = {  # key: (label, higher_is_better, per-scenario value)
        "valid_strict": ("Strictly valid plans (% of turns)", True, lambda k: rate(by[k], "valid_strict")),
        "valid_decision": ("Decision-valid plans (% of turns)", True, lambda k: rate(by[k], "valid_decision")),
        "valid_headline": ("Headline-valid plans (% of turns)", True, lambda k: rate(by[k], "valid_headline")),
        "valid_decision_change": ("Decision-valid plans on change turns (%)", True,
                                  lambda k: rate(by[k], "valid_decision", change)),
        "valid_headline_change": ("Headline-valid plans on change turns (%)", True,
                                  lambda k: rate(by[k], "valid_headline", change)),
        "infeasible_recall": ("At-risk detected when truly at risk (%)", True,
                              lambda k: rate(by[k], "pred_at_risk",
                                             lambda r: r["truth_at_risk"] == 1)),
        "infeasible_false_alarm": ("At-risk claimed when truly not at risk (%)", False,
                                   lambda k: rate(by[k], "pred_at_risk",
                                                  lambda r: r["truth_at_risk"] == 0)),
        "probe_stale": ("Updates left at the old value (% of probes with a previous value)", False,
                        lambda k: 100 * sum(p["stale"] for p in probes[k]) / len(probes[k]) if probes[k] else None),
        "probe_passed": ("Updates applied correctly (% of probes with a previous value)", True,
                         lambda k: 100 * sum(p["passed"] for p in probes[k]) / len(probes[k]) if probes[k] else None),
    }

    scen_ids = sorted({r["scenario"] for r in rows})
    result = {"scenarios": scen_ids, "metrics": {}}
    for key, (label, hib, fn) in metrics.items():
        vals = {m: {s: fn((s, m)) for s in scen_ids} for m in METHODS}
        paired = [s for s in scen_ids if all(vals[m][s] is not None for m in METHODS)]
        entry = {"label": label, "higher_is_better": hib, "n_paired": len(paired), "methods": {}}
        for m in METHODS:
            xs = [vals[m][s] for s in scen_ids if vals[m][s] is not None]
            mu, lo, hi = boot_ci(xs)
            e = {"mean": mu, "lo": lo, "hi": hi, "n": len(xs), "per_scenario": vals[m]}
            if m != REF:
                e["p_vs_structured"] = wilcoxon_exact([vals[REF][s] for s in paired], [vals[m][s] for s in paired])
            entry["methods"][m] = e
        entry["friedman_p"] = friedman_p([[vals[m][s] for m in METHODS] for s in paired]) if len(paired) > 1 else None
        result["metrics"][key] = entry
    n_change = sum(r["truth_plan_changed"] for r in rows if r["method"] == REF)
    n_at_risk = sum(r["truth_at_risk"] for r in rows if r["method"] == REF)
    result["counts"] = {"turns_per_method": sum(1 for r in rows if r["method"] == REF),
                        "change_turns": n_change, "truly_at_risk_turns": n_at_risk,
                        "probes_with_previous_value": {m: sum(len(probes[(s, m)]) for s in scen_ids)
                                                       for m in METHODS}}
    (out / "rq1.json").write_text(json.dumps(result, indent=1))

    star = lambda p: "" if p is None else "**" if p < 0.01 else "*" if p < 0.05 else ""
    lines = ["# RQ1: plan validity by memory method", "",
             "Mean over scenarios [95% bootstrap CI]. * p<0.05, ** p<0.01, exact Wilcoxon signed-rank against "
             "structured temporal over paired scenarios (n in last column). Friedman test across the four methods.",
             f"Turns per method: {result['counts']['turns_per_method']}; change turns: {n_change}; "
             f"truly at-risk turns: {n_at_risk}; probes with a previous value: "
             f"{result['counts']['probes_with_previous_value']}.", "",
             "| Metric | " + " | ".join(METHODS) + " | Friedman p | n |",
             "|---|" + "---|" * (len(METHODS) + 2)]
    for key, e in result["metrics"].items():
        best = (max if e["higher_is_better"] else min)(METHODS, key=lambda m: e["methods"][m]["mean"])
        cells = []
        for m in METHODS:
            x = e["methods"][m]
            c = f"{x['mean']:.1f} [{x['lo']:.1f}, {x['hi']:.1f}]{star(x.get('p_vs_structured'))}"
            cells.append(f"**{c}**" if m == best else c)
        fp = e["friedman_p"]
        lines.append(f"| {e['label']} | " + " | ".join(cells) + f" | {'' if fp is None else f'{fp:.3g}'} | "
                     f"{e['n_paired']} |")
    (out / "summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
