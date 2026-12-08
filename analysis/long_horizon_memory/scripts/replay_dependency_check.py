"""RQ2: does checking a plan's recorded dependencies reduce unnecessary replanning without more invalid plans?

    python replay_dependency_check.py <scenarios_dir> <run_dir> <csv_dir> <out_dir>

An offline replay over the profiles already saved in `<run_dir>/raw/`. It makes no LLM calls: the extractor's output
for every turn is fixed, and only the replanning policy changes.

Why the check has to look at the message
----------------------------------------
The planner is deterministic, so pi(P_t) != pi(P_{t-1}) already implies that some field the plan reads has changed.
A check that only asks "did a dependency of the plan change in the profile?" therefore never blocks a replan and is
identical to always replanning (the `profile_diff` policy below confirms this). Spurious replans come from the
extractor changing facts the user did not mention. So the check records, for each fact the plan depends on, the
evidence for it, and on each turn accepts a change to a dependency only if the new message supports that change.

Policies
--------
always          Plan from the extractor's profile P_t every turn (the current system; reproduces `turns.csv`).
profile_diff    Replan only if a plan dependency differs between P_{t-1} and P_t. Equivalent to `always`.
evidence_w1     Keep a committed profile C_t and plan from it. Each proposed change between C_{t-1} and P_t (an item
                added, removed or edited; a scalar set or changed) is accepted only if the latest user message
                mentions the item (a content word of its name, or a keyword for its section) or one of the item's new
                numbers. Otherwise the committed fact is kept, so the plan does not change.
evidence_w2     The same, with the latest two user messages as evidence (for late updates and clarification answers).
oracle_turn     Upper bound, not deployable: accept every proposed change on turns where the true profile changes,
                reject every change on turns where it does not.

The check rules (keywords, stop words, the number tolerance) were fixed before the replay was run and were not tuned
on its results.

Outputs (in <out_dir>): `turns.csv` (one row per scenario x method x policy x turn), `stats.json` (means with 95%
bootstrap CIs, exact Wilcoxon signed-rank tests of each policy against `always`), `summary.md` (the tables).
"""

from __future__ import annotations

import csv
import itertools
import json
import random
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from metrics import changed, facts, flip, one_off_amounts, repair_keys  # noqa: E402

from finagent.diff import diff_profiles  # noqa: E402
from finagent.eval.checks import compare_plans, match_items  # noqa: E402
from finagent.eval.data import load_scenarios  # noqa: E402
from finagent.schema import FinancialProfile  # noqa: E402

METHODS = ["structured_temporal", "full_history", "rolling_summary", "transcript_retrieval"]
POLICIES = ["always", "profile_diff", "evidence_w1", "evidence_w2", "oracle_turn"]
LISTS = {"income": "source", "recurring_expenses": "name", "one_time_expenses": "name",
         "savings_goals": "name", "debts": "name"}
RETIREMENT_FIELDS = ("current_age", "target_retirement_age", "current_balance", "monthly_contribution", "target",
                     "desired_annual_spending")

# ---------- evidence rules (fixed before the replay was run) ----------

STOP = {"the", "and", "for", "with", "from", "my", "our", "new", "old", "other", "misc", "monthly", "weekly",
        "annual", "yearly", "bill", "bills", "payment", "payments", "cost", "costs", "fee", "fees", "plan", "fund",
        "expense", "expenses", "one", "time", "account", "total", "amount", "per", "month", "year"}
SECTION_WORDS = {
    "income": {"salary", "paycheck", "pay", "paid", "raise", "income", "job", "hired", "bonus", "wage", "wages",
               "promotion", "promoted", "laid", "fired", "quit", "freelance", "client", "clients", "gig", "side"},
    "debts": {"loan", "loans", "debt", "card", "apr", "interest", "owe", "payoff", "minimum"},
    "savings_goals": {"goal", "goals", "save", "saving", "target"},
    "recurring_expenses": set(),
    "one_time_expenses": set(),
    "current_savings_balance": {"savings", "saving", "saved", "deposit", "deposited", "transfer", "transferred",
                                "emergency", "hysa", "balance"},
    "retirement": {"retire", "retirement", "retiring", "401k", "401", "ira", "roth", "pension", "age", "old",
                   "birthday", "turned"},
    "overall_savings_target": {"save", "saving", "savings", "percent", "target"},
}
NUM_WORDS = {w: i for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
    "seventeen eighteen nineteen".split())}
NUM_WORDS.update({w: 10 * i for i, w in enumerate("twenty thirty forty fifty sixty seventy eighty ninety".split(), 2)})
SCALE_WORDS = {"hundred": 100, "thousand": 1000, "grand": 1000, "million": 1_000_000}
NUMBER_RE = re.compile(r"\$?(\d[\d,]*(?:\.\d+)?)\s*(k\b|K\b)?")


def words(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())


def numbers_in(text: str) -> set[float]:
    """Numbers written as digits ('$1,200', '1.2k', '4%') or in words ('thirty', 'one thousand one hundred forty')."""
    out = set()
    for m in NUMBER_RE.finditer(text):
        try:
            v = float(m.group(1).replace(",", ""))
        except ValueError:
            continue
        out.add(v * 1000 if m.group(2) else v)
    run, total, current = [], 0, 0
    for w in words(text) + ["<end>"]:
        if w in NUM_WORDS or w in SCALE_WORDS or (w == "and" and run):
            run.append(w)
            if w in NUM_WORDS:
                current += NUM_WORDS[w]
                out.add(float(NUM_WORDS[w]))
            elif w in SCALE_WORDS:
                current = max(current, 1) * SCALE_WORDS[w]
                if SCALE_WORDS[w] >= 1000:
                    total, current = total + current, 0
            continue
        if run:
            out.add(float(total + current))
        run, total, current = [], 0, 0
    return out


def name_tokens(name: str) -> set[str]:
    return {w for w in words(name) if len(w) >= 3 and w not in STOP}


def mentioned(token: str, text_words: set[str]) -> bool:
    """Exact word for short tokens; shared stem (all but the last three letters, at least 4) for longer ones."""
    if len(token) < 4:
        return token in text_words
    stem = token[:max(4, len(token) - 3)]
    return any(w.startswith(stem) for w in text_words)


def numeric_values(d, prefix="") -> dict[str, float]:
    out = {}
    if isinstance(d, dict):
        for k, v in d.items():
            out.update(numeric_values(v, f"{prefix}{k}."))
    elif isinstance(d, (int, float)) and not isinstance(d, bool):
        out[prefix[:-1]] = float(d)
    return out


def number_supported(values, nums: set[float]) -> bool:
    return any(v >= 1 and any(abs(n - v) <= 0.005 * max(1.0, abs(v)) for n in nums) for v in values)


class Evidence:
    def __init__(self, text: str):
        self.words, self.nums = set(words(text)), numbers_in(text)

    def supports(self, section: str, names: list[str], values) -> tuple[bool, str]:
        for n in names:
            if any(mentioned(t, self.words) for t in name_tokens(n)):
                return True, "name"
        if any(mentioned(t, self.words) for t in SECTION_WORDS.get(section, ())):
            return True, "section"
        if number_supported(values, self.nums):
            return True, "number"
        return False, ""


# ---------- the committed profile ----------

def gate(committed: FinancialProfile, proposed: FinancialProfile, decide) -> tuple[FinancialProfile, list[dict]]:
    """Merge `proposed` into `committed`, keeping only the changes `decide(section, kind, names, values)` accepts.

    Returns the new committed profile and one log entry per proposed change.
    """
    c, p = committed.model_dump(mode="json"), proposed.model_dump(mode="json")
    out, log = dict(c), []
    out["meta"] = p["meta"]

    def record(section, kind, names, values):
        ok, why = decide(section, kind, names, values)
        log.append({"section": section, "kind": kind, "accepted": ok, "why": why})
        return ok

    for lst, key in LISTS.items():
        c_items, p_items = getattr(committed, lst), getattr(proposed, lst)
        pairs = match_items(c_items, p_items, lst)  # (index in committed, index in proposed)
        paired_c, paired_p = {i for i, _ in pairs}, {j for _, j in pairs}
        new_items = []
        for i, j in sorted(pairs):
            old, new = c[lst][i], p[lst][j]
            o = {k: v for k, v in old.items() if k != key}
            n = {k: v for k, v in new.items() if k != key}
            if o == n:
                new_items.append(old)  # a rename only: the plan does not read names, keep the committed item
                continue
            nv, ov = numeric_values(n), numeric_values(o)
            changed_vals = [v for f, v in nv.items() if ov.get(f) != v]
            keep_new = record(lst, "edit", [old[key], new[key]], changed_vals)
            new_items.append(new if keep_new else old)
        for i, old in enumerate(c[lst]):
            if i not in paired_c and not record(lst, "remove", [old[key]], numeric_values(old).values()):
                new_items.append(old)
        for j, new in enumerate(p[lst]):
            if j not in paired_p and record(lst, "add", [new[key]], numeric_values(new).values()):
                new_items.append(new)
        out[lst] = new_items

    if c["current_savings_balance"] != p["current_savings_balance"]:
        v = [p["current_savings_balance"]] if p["current_savings_balance"] is not None else []
        if record("current_savings_balance", "set", [], v):
            out["current_savings_balance"] = p["current_savings_balance"]
    if c["overall_savings_target"] != p["overall_savings_target"]:
        if record("overall_savings_target", "set", [], numeric_values(p["overall_savings_target"] or {}).values()):
            out["overall_savings_target"] = p["overall_savings_target"]
    if c["retirement"] != p["retirement"]:
        cr, pr = c["retirement"] or {}, p["retirement"] or {}
        merged, any_accepted = dict(cr), False
        for f in RETIREMENT_FIELDS:
            if cr.get(f) != pr.get(f):
                v = [pr[f]] if pr.get(f) is not None else []
                if record("retirement", "set", [], v):
                    merged[f], any_accepted = pr.get(f), True
        if any_accepted:
            out["retirement"] = merged if (p["retirement"] is not None or any(merged.values())) else None
    return FinancialProfile.model_validate(out), log


# ---------- replay ----------

def replay(scen, raw, policy, truth_profiles, truth_facts, one_off, empty):
    n = len(scen.turns)
    texts = [t.text for t in scen.turns]
    prev_c, prev_f, prev_keys = empty, facts(empty), {}
    prev_p = empty
    rows = []
    for t in range(1, n + 1):
        r = raw[t - 1]
        err = r["status"] == "error"
        proposed = prev_p if err else FinancialProfile.model_validate(r["profile"])
        truth_prev = truth_profiles[t - 2] if t > 1 else empty
        truth_changed = not diff_profiles(truth_prev, truth_profiles[t - 1]).is_empty
        log = []
        if policy in ("always", "profile_diff"):
            committed = proposed
        else:
            if policy == "oracle_turn":
                decide = lambda *_: (truth_changed, "oracle" if truth_changed else "")
            else:
                w = 1 if policy == "evidence_w1" else 2
                ev = Evidence("\n".join(texts[max(0, t - w):t]))
                decide = lambda section, kind, names, values: ev.supports(section, names, list(values))
            committed, log = gate(prev_c, proposed, decide)
        f = facts(committed)
        if policy == "profile_diff" and diff_profiles(prev_c, committed).is_empty:
            f = prev_f  # no dependency changed: keep the previous plan
        keys = repair_keys(committed, truth_profiles[t - 1], one_off)
        new = {k for k in keys if k not in prev_keys}
        tf_prev = truth_facts[t - 2] if t > 1 else facts(empty)
        plan_changed, truth_plan_changed = changed(f, prev_f), changed(truth_facts[t - 1], tf_prev)
        grades = compare_plans(f, truth_facts[t - 1]).checks
        rows.append({
            "scenario": scen.id, "turn": t, "n_turns": n, "event": scen.turns[t - 1].event,
            "truth_profile_changed": int(truth_changed),
            "outstanding": len(keys), "repair_events": len(new),
            "plan_changed": int(plan_changed), "truth_plan_changed": int(truth_plan_changed),
            "spurious_replan": int(plan_changed and not truth_plan_changed),
            "missed_replan": int(truth_plan_changed and not plan_changed),
            "decision_flip": int(flip(f, prev_f)),
            "plan_errors": sum(c.passed is False for c in grades),
            "plan_checks": sum(c.passed is not None for c in grades),
            "plan_invalid": int(any(c.passed is False for c in grades)),
            "proposals": len(log), "accepted": sum(e["accepted"] for e in log),
            "rejected": sum(not e["accepted"] for e in log),
            "rejected_on_true_change_turn": sum(not e["accepted"] for e in log) if truth_changed else 0,
            "accepted_on_no_change_turn": 0 if truth_changed else sum(e["accepted"] for e in log),
        })
        prev_c, prev_f, prev_keys, prev_p = committed, f, keys, proposed
    return rows


# ---------- statistics (no scipy needed) ----------

RNG = random.Random(0)


def boot_ci(x, n=10_000):
    m = sum(x) / len(x)
    means = sorted(sum(RNG.choice(x) for _ in x) / len(x) for _ in range(n))
    return m, means[int(0.025 * n)], means[int(0.975 * n) - 1]


def wilcoxon_exact(a, b):
    """Two-sided exact Wilcoxon signed-rank p (zero differences dropped, average ranks for ties)."""
    d = [x - y for x, y in zip(a, b) if abs(x - y) > 1e-12]
    if not d:
        return 1.0
    order = sorted(range(len(d)), key=lambda i: abs(d[i]))
    ranks = [0.0] * len(d)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and abs(abs(d[order[j + 1]]) - abs(d[order[i]])) < 1e-12:
            j += 1
        for k in range(i, j + 1):
            ranks[order[k]] = (i + j) / 2 + 1
        i = j + 1
    obs = sum(r for r, x in zip(ranks, d) if x > 0)
    mean = sum(ranks) / 2
    dist = [sum(r for r, s in zip(ranks, signs) if s) for signs in itertools.product((0, 1), repeat=len(d))]
    return sum(abs(v - mean) >= abs(obs - mean) - 1e-9 for v in dist) / len(dist)


METRICS = {  # key: (label, per-scenario value from rows)
    "spurious_replans": ("Spurious replans / 100 turns", lambda rs: 100 * sum(r["spurious_replan"] for r in rs) / len(rs)),
    "replans": ("All replans / 100 turns", lambda rs: 100 * sum(r["plan_changed"] for r in rs) / len(rs)),
    "missed_replans": ("Missed replans / 100 turns", lambda rs: 100 * sum(r["missed_replan"] for r in rs) / len(rs)),
    "decision_flips": ("Decision flips / 100 turns", lambda rs: 100 * sum(r["decision_flip"] for r in rs) / len(rs)),
    "invalid_plan_rate": ("Invalid plans (% of turns)", lambda rs: 100 * sum(r["plan_invalid"] for r in rs) / len(rs)),
    "plan_errors": ("Plan checks wrong per turn", lambda rs: sum(r["plan_errors"] for r in rs) / len(rs)),
    "outstanding": ("Outstanding repairs per turn", lambda rs: sum(r["outstanding"] for r in rs) / len(rs)),
    "repair_events": ("Repair events / 100 turns", lambda rs: 100 * sum(r["repair_events"] for r in rs) / len(rs)),
    "final_plan_errors": ("Plan checks wrong at the last turn", lambda rs: rs[-1]["plan_errors"]),
    "rejected_share": ("Proposed changes rejected (%)",
                       lambda rs: 100 * sum(r["rejected"] for r in rs) / max(1, sum(r["proposals"] for r in rs))),
}
LOWER_BETTER = {"spurious_replans", "missed_replans", "invalid_plan_rate", "plan_errors", "outstanding",
                "repair_events", "final_plan_errors", "decision_flips"}


def main() -> None:
    SCEN, RUN, CSV_DIR, OUT = map(Path, sys.argv[1:5])
    OUT.mkdir(parents=True, exist_ok=True)
    scenarios = {s.id: s for s in load_scenarios(SCEN)}
    rows = []
    for sid, s in sorted(scenarios.items()):
        truth_profiles = [t.profile() for t in s.turns]
        truth_facts = [facts(p) for p in truth_profiles]
        one_off = one_off_amounts(CSV_DIR, sid)
        empty = FinancialProfile.model_validate({"meta": s.turns[0].expected_profile["meta"]})
        for method in METHODS:
            path = RUN / "raw" / f"{sid}__{method}.json"
            raw = json.loads(path.read_text())
            if len(raw) < len(s.turns):
                print(f"skip {path.stem}: incomplete", file=sys.stderr)
                continue
            for policy in POLICIES:
                rows += [{"method": method, "policy": policy, **r}
                         for r in replay(s, raw, policy, truth_profiles, truth_facts, one_off, empty)]
            print(f"{sid} {method}", file=sys.stderr)

    with open(OUT / "turns.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    groups = {}
    for r in rows:
        groups.setdefault((r["method"], r["policy"], r["scenario"]), []).append(r)
    sids = sorted(scenarios)
    vals = lambda key, m, p: [METRICS[key][1](groups[(m, p, s)]) for s in sids]
    summary, tests = {}, {}
    for key in METRICS:
        for m in METHODS:
            for p in POLICIES:
                summary.setdefault(key, {}).setdefault(m, {})[p] = boot_ci(vals(key, m, p))
                if p != "always":
                    a, b = vals(key, m, p), vals(key, m, "always")
                    d = [x - y for x, y in zip(a, b)]
                    _, lo, hi = boot_ci(d)
                    tests.setdefault(key, {}).setdefault(m, {})[p] = {
                        "mean_diff": sum(d) / len(d), "diff_ci": [lo, hi], "p": wilcoxon_exact(a, b),
                        "lower": sum(x < -1e-12 for x in d), "higher": sum(x > 1e-12 for x in d)}
    (OUT / "stats.json").write_text(json.dumps({"summary": summary, "tests_vs_always": tests, "scenarios": sids,
                                                 "methods": METHODS, "policies": POLICIES}, indent=1))

    def cell(key, m, p):
        mean, lo, hi = summary[key][m][p]
        star = ""
        if p != "always":
            pv = tests[key][m][p]["p"]
            star = "**" if pv < 0.01 else "*" if pv < 0.05 else ""
        return f"{mean:.1f} [{lo:.1f}, {hi:.1f}]{star}"

    lines = ["# RQ2 replay: dependency check vs. always replanning", "",
             f"{len(sids)} scenarios x {len(METHODS)} memory methods x {len(POLICIES)} policies. "
             "Mean over scenarios [95% bootstrap CI]. * p<0.05, ** p<0.01, exact Wilcoxon signed-rank against "
             "`always` for the same memory method over the 10 paired scenarios.", ""]
    head = ["spurious_replans", "missed_replans", "plan_errors", "final_plan_errors", "decision_flips", "outstanding",
            "repair_events"]
    lines += ["## Headline: `evidence_w1` minus `always` (paired by scenario)", "",
              "Mean paired difference [95% bootstrap CI of the difference], exact Wilcoxon p, and how many of the 10 "
              "scenarios went down / up. Negative is better for every row.", "",
              "| Metric | " + " | ".join(METHODS) + " |", "|---|" + "---|" * len(METHODS)]
    for key in head:
        cells = []
        for m in METHODS:
            t = tests[key][m]["evidence_w1"]
            cells.append(f"{t['mean_diff']:+.1f} [{t['diff_ci'][0]:+.1f}, {t['diff_ci'][1]:+.1f}], "
                         f"p={t['p']:.3f}, {t['lower']}↓/{t['higher']}↑")
        lines.append(f"| {METRICS[key][0]} | " + " | ".join(cells) + " |")
    lines.append("")
    for key in METRICS:
        lines += [f"## {METRICS[key][0]}", "", "| Policy | " + " | ".join(METHODS) + " |",
                  "|---|" + "---|" * len(METHODS)]
        lines += [f"| {p} | " + " | ".join(cell(key, m, p) for m in METHODS) + " |" for p in POLICIES]
        lines.append("")
    (OUT / "summary.md").write_text("\n".join(lines))
    print(f"{len(rows)} rows -> {OUT}")


if __name__ == "__main__":
    main()
