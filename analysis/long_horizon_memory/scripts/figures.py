"""Figures and tables for the long-horizon memory study.

    python figures.py <data_dir> <analysis.json> <out_dir>

Reads turns.csv (from metrics.py) and the probe results in analysis.json (from analyse.py).
Writes PDF (vector, for LaTeX) and PNG (for slides) of every figure, plus results tables
(Markdown and LaTeX) and stats.json. The unit of analysis is the scenario: every rate is computed
per scenario and method, then averaged over scenarios; 95% CIs are percentile bootstrap over
scenarios (10,000 resamples); paired tests are exact Wilcoxon signed-rank over scenarios.
"""

from __future__ import annotations

import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

DATA, ANALYSIS, OUT = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
OUT.mkdir(parents=True, exist_ok=True)
RNG = np.random.default_rng(0)

# ---------- style: one fixed colour per method (validated categorical slots 1-4, adjacent pairs) ----------
METHODS = ["structured_temporal", "full_history", "rolling_summary", "transcript_retrieval"]
LABEL = {"structured_temporal": "Structured temporal", "full_history": "Full history",
         "rolling_summary": "Rolling summary", "transcript_retrieval": "Transcript retrieval"}
COLOR = {"structured_temporal": "#257de0", "full_history": "#f47230", "rolling_summary": "#00b894",
         "transcript_retrieval": "#f2a600"}
MARKER = {"structured_temporal": "o", "full_history": "s", "rolling_summary": "^", "transcript_retrieval": "D"}
INK, INK2, GRID, NEUTRAL = "#191919", "#666666", "#e6e6e6", "#9c9c9c"
TEXTWIDTH = 5.5  # ICLR text width, inches

mpl.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"],
    "font.size": 8, "axes.titlesize": 8.5, "axes.labelsize": 8, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
    "legend.fontsize": 7.5, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
    "text.color": INK, "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "xtick.major.size": 2.5, "ytick.major.size": 2.5, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True,
    "axes.titleweight": "semibold", "axes.titlelocation": "left", "legend.frameon": False,
    "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.dpi": 300, "figure.dpi": 150,
})


def save(fig, name):
    fig.savefig(OUT / f"{name}.pdf", bbox_inches="tight")
    fig.savefig(OUT / f"{name}.png", bbox_inches="tight", dpi=300)
    plt.close(fig)
    print("wrote", name)


# ---------- data ----------
rows = list(csv.DictReader(open(DATA / "turns.csv")))
NUM = [k for k in rows[0] if k not in ("scenario", "method", "event", "status", "expected_status")]
for r in rows:
    for k in NUM:
        r[k] = float(r[k]) if r[k] not in ("", "None") else np.nan
cases = defaultdict(list)
for r in rows:
    cases[(r["scenario"], r["method"])].append(r)
SCEN = sorted({s for s, _ in cases})
METHODS = [m for m in METHODS if any((s, m) in cases for s in SCEN)]
COMPLETE = [s for s in SCEN if all((s, m) in cases for m in METHODS)]  # paired analyses use these


def per100(col):
    return lambda rs: 100 * np.nansum([r[col] for r in rs]) / len(rs)


def mean_of(col):
    return lambda rs: float(np.nanmean([r[col] for r in rs]))


METRICS = {
    "repair_events": ("Repair events / 100 turns", per100("repair_events")),
    "spurious_replans": ("Spurious replans / 100 turns", per100("spurious_replan")),
    "outstanding": ("Outstanding repairs (mean per turn)", mean_of("outstanding")),
    "missed_replans": ("Missed replans / 100 turns", per100("missed_replan")),
    "plan_changes": ("Plan changes / 100 turns", per100("pred_plan_changed")),
    "decision_flips": ("Decision flips / 100 turns", per100("decision_flip")),
    "plan_errors": ("Plan checks wrong (mean per turn)", mean_of("plan_errors")),
    "repairs_resolved": ("Repairs undone / 100 turns", per100("repairs_resolved")),
    "unneeded_questions": ("Unneeded questions / 100 turns", per100("unneeded_question")),
    "extraction_errors": ("Failed turns / 100 turns", per100("extraction_error")),
    "tokens_per_turn": ("LLM tokens per turn (k)",
                        lambda rs: np.nanmean([r["prompt_tokens"] + r["completion_tokens"] for r in rs]) / 1000),
}
TRUTH = {"plan_changes": per100("truth_plan_changed"), "decision_flips": per100("truth_decision_flip")}


def values(metric, method, scen=None):
    fn = METRICS[metric][1]
    return np.array([fn(cases[(s, method)]) for s in (scen or SCEN) if (s, method) in cases])


def boot_ci(x, n=10_000):
    x = np.asarray(x, float)
    means = x[RNG.integers(0, len(x), (n, len(x)))].mean(1)
    return float(x.mean()), float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))


def truth_value(metric):
    return float(np.mean([TRUTH[metric](cases[(s, METHODS[0])]) for s in SCEN]))


# ---------- stats ----------
summary = {}
for key in METRICS:
    summary[key] = {}
    for m in METHODS:
        mu, lo, hi = boot_ci(values(key, m))
        summary[key][m] = {"mean": mu, "lo": lo, "hi": hi, "n": int(len(values(key, m)))}
ref = "structured_temporal"
tests = {}
for key in METRICS:
    tests[key] = {}
    for m in METHODS:
        if m == ref:
            continue
        a, b = values(key, ref, COMPLETE), values(key, m, COMPLETE)
        d = a - b
        p = float(stats.wilcoxon(a, b, method="exact").pvalue) if np.any(d != 0) else 1.0
        tests[key][m] = {"mean_diff": float(d.mean()), "p": p, "n_pairs": len(d),
                         "wins": int((d < 0).sum()), "ties": int((d == 0).sum())}
    if len(METHODS) >= 3:
        mat = np.array([values(key, m, COMPLETE) for m in METHODS]).T
        tests[key]["friedman_p"] = float(stats.friedmanchisquare(*mat.T).pvalue)
(OUT / "stats.json").write_text(json.dumps({"summary": summary, "tests_vs_structured": tests,
                                            "scenarios": SCEN, "paired_scenarios": COMPLETE,
                                            "truth": {k: truth_value(k) for k in TRUTH}}, indent=1))


def fmt_p(p):
    return "<0.001" if p < 0.001 else f"{p:.3f}"


# ---------- table ----------
TABLE = ["repair_events", "spurious_replans", "decision_flips", "missed_replans", "outstanding", "plan_errors",
         "unneeded_questions", "extraction_errors", "tokens_per_turn"]
LOWER_BETTER = set(TABLE)
md = ["| Metric | " + " | ".join(LABEL[m] for m in METHODS) + " |", "|---|" + "---|" * len(METHODS)]
tex = [r"\begin{tabular}{l" + "c" * len(METHODS) + "}", r"\toprule",
       "Metric & " + " & ".join(LABEL[m] for m in METHODS) + r" \\", r"\midrule"]
for key in TABLE:
    s = summary[key]
    best = min(METHODS, key=lambda m: s[m]["mean"])
    cells_md, cells_tex = [], []
    for m in METHODS:
        txt = f"{s[m]['mean']:.1f} [{s[m]['lo']:.1f}, {s[m]['hi']:.1f}]"
        star = ""
        if m != ref and tests[key][m]["p"] < 0.05:
            star = "*" if tests[key][m]["p"] >= 0.01 else "**"
        cells_md.append((f"**{txt}**" if m == best else txt) + star)
        t = f"{s[m]['mean']:.1f}" + r"\,{\scriptsize[" + f"{s[m]['lo']:.1f}, {s[m]['hi']:.1f}" + "]}"
        cells_tex.append((r"\textbf{" + t + "}" if m == best else t) + (f"$^{{{star}}}$" if star else ""))
    md.append(f"| {METRICS[key][0]} | " + " | ".join(cells_md) + " |")
    tex.append(METRICS[key][0].replace("/", r"/").replace("%", r"\%") + " & " + " & ".join(cells_tex) + r" \\")
tex += [r"\bottomrule", r"\end{tabular}"]
note = (f"Mean over {len(SCEN)} scenarios [95% bootstrap CI]. Bold: best (lowest). * p<0.05, ** p<0.01, exact "
        f"Wilcoxon signed-rank vs. structured temporal over {len(COMPLETE)} paired scenarios. Ground-truth rates: "
        f"plan changes {truth_value('plan_changes'):.1f}, decision flips {truth_value('decision_flips'):.1f} per 100 turns.")
(OUT / "table_main.md").write_text("\n".join(md) + "\n\n" + note + "\n")
(OUT / "table_main.tex").write_text("\n".join(tex) + "\n% " + note + "\n")


# ---------- Figure 1: headline dot plot ----------
def dot_panel(ax, key, order, title, xlabel, truth=None):
    ys = np.arange(len(order))[::-1]
    for y, m in zip(ys, order):
        v = values(key, m)
        jitter = RNG.uniform(-0.18, 0.18, len(v))
        ax.scatter(v, y + jitter, s=7, color=COLOR[m], alpha=0.35, linewidths=0, zorder=2)
        s = summary[key][m]
        ax.plot([s["lo"], s["hi"]], [y, y], color=INK, lw=1.2, zorder=3, solid_capstyle="round")
        ax.scatter([s["mean"]], [y], s=42, color=COLOR[m], marker=MARKER[m], edgecolors="white", linewidths=1.2,
                   zorder=4)
        ax.annotate(f"{s['mean']:.1f}", (s["mean"], y), xytext=(0, 6.5), textcoords="offset points", ha="center",
                    va="bottom", fontsize=6.8, color=INK)
    if truth is not None:
        ax.axvline(truth, color=INK2, lw=0.8, ls=(0, (3, 2)), zorder=1)
        ax.annotate("ground truth", (truth, ys[0] + 0.45), xytext=(3, 0), textcoords="offset points", fontsize=6.5,
                    color=INK2, va="center")
    ax.set_yticks(ys)
    ax.set_yticklabels([LABEL[m] for m in order])
    ax.set_ylim(-0.6, len(order) - 0.4)
    ax.set_xlim(left=0)
    ax.grid(axis="y", visible=False)
    ax.set_title(title)
    ax.set_xlabel(xlabel)


order = sorted(METHODS, key=lambda m: summary["repair_events"][m]["mean"])
fig, axes = plt.subplots(1, 3, figsize=(TEXTWIDTH, 1.95), sharey=True, gridspec_kw={"wspace": 0.14})
dot_panel(axes[0], "repair_events", order, "(a) Repairs", "repair events / 100 turns")
dot_panel(axes[1], "spurious_replans", order, "(b) Replanning", "spurious replans / 100 turns")
dot_panel(axes[2], "outstanding", order, "(c) Snapshot accuracy", "outstanding repairs per turn")
for ax in axes[1:]:
    ax.tick_params(axis="y", length=0)
save(fig, "fig1_headline")


# ---------- Figure 2: snapshot accuracy vs stability over the conversation ----------
GRIDX = np.linspace(0, 1, 41)


def curve(m, fn):
    per = []
    for s in SCEN:
        rs = cases.get((s, m))
        if not rs:
            continue
        x = np.array([r["turn"] / r["n_turns"] for r in rs])
        per.append(np.interp(GRIDX, np.r_[0, x], np.r_[0, fn_vals(rs, fn)]))  # empty profile before turn 1
    per = np.array(per)
    means = per[RNG.integers(0, len(per), (4000, len(per)))].mean(1)
    return per.mean(0), np.percentile(means, 2.5, 0), np.percentile(means, 97.5, 0)


def fn_vals(rs, fn):
    if fn == "cum":
        return 100 * np.cumsum([r["repair_events"] for r in rs]) / rs[0]["n_turns"]
    if fn == "cum_replan":
        return 100 * np.cumsum([r["spurious_replan"] for r in rs]) / rs[0]["n_turns"]
    return np.array([r["outstanding"] for r in rs])


fig, axes = plt.subplots(1, 3, figsize=(TEXTWIDTH, 1.9), gridspec_kw={"wspace": 0.38})
panels = [("out", "(a) Outstanding repairs", "repairs needed now"),
          ("cum", "(b) Repair events (cum.)", "per 100 turns"),
          ("cum_replan", "(c) Spurious replans (cum.)", "per 100 turns")]
for ax, (fn, title, ylab) in zip(axes, panels):
    ends = []
    for m in METHODS:
        mu, lo, hi = curve(m, fn)
        ax.fill_between(GRIDX, lo, hi, color=COLOR[m], alpha=0.15, linewidth=0)
        ax.plot(GRIDX, mu, color=COLOR[m], lw=1.5, label=LABEL[m])
        ends.append((mu[-1], m))
    ax.set_title(title)
    ax.set_ylabel(ylab)
    ax.set_xlim(0, 1)
    ax.set_ylim(bottom=0)
    ax.set_xticks([0, 0.5, 1])
    ax.set_xticklabels(["start", "middle", "end"])
handles = [mpl.lines.Line2D([], [], color=COLOR[m], lw=1.5, label=LABEL[m]) for m in METHODS]
fig.supxlabel("position in conversation (normalised by length)", fontsize=7.5, y=-0.04)
fig.legend(handles=handles, loc="upper center", ncol=4, bbox_to_anchor=(0.5, 1.1), handlelength=1.6)
save(fig, "fig2_stability_over_time")


# ---------- Figure 3: replanning timeline for the longest scenario ----------
long_s = max(SCEN, key=lambda s: cases[(s, METHODS[0])][0]["n_turns"])
avail = [m for m in METHODS if (long_s, m) in cases]
fig, ax = plt.subplots(figsize=(TEXTWIDTH, 0.38 * (len(avail) + 1) + 0.55))
truth_rs = cases[(long_s, avail[0])]
n = int(truth_rs[0]["n_turns"])
rows_y = {"truth": len(avail)}
ax.vlines([r["turn"] for r in truth_rs if r["truth_plan_changed"]], len(avail) - 0.32, len(avail) + 0.32, color=INK,
          lw=1.1)
for i, m in enumerate(avail):
    y = len(avail) - 1 - i
    rs = cases[(long_s, m)]
    nec = [r["turn"] for r in rs if r["pred_plan_changed"] and r["truth_plan_changed"]]
    spur = [r["turn"] for r in rs if r["spurious_replan"]]
    missed = [r["turn"] for r in rs if r["missed_replan"]]
    ax.vlines(nec, y - 0.32, y + 0.32, color=NEUTRAL, lw=1.1)
    ax.vlines(spur, y - 0.32, y + 0.32, color=COLOR[m], lw=1.1)
    ax.scatter(missed, [y - 0.45] * len(missed), marker="^", s=9, color=INK, linewidths=0, zorder=3)
    ax.annotate(f"{len(spur)} spurious · {len(missed)} missed", (n + 2, y), va="center", fontsize=6.8, color=INK2,
                annotation_clip=False)
ax.annotate(f"{sum(r['truth_plan_changed'] for r in truth_rs):.0f} real changes", (n + 2, len(avail)), va="center",
            fontsize=6.8, color=INK2, annotation_clip=False)
ax.set_yticks(range(len(avail) + 1))
ax.set_yticklabels([LABEL[m] for m in avail][::-1] + ["Ground truth"])
ax.set_xlim(0.5, n + 0.5)
ax.set_ylim(-0.75, len(avail) + 0.5)
ax.grid(axis="y", visible=False)
ax.set_xlabel("turn")
ax.tick_params(axis="y", length=0)
ax.spines["left"].set_visible(False)
leg = [mpl.lines.Line2D([], [], color=NEUTRAL, lw=1.4, label="replan matching a real change"),
       mpl.lines.Line2D([], [], color=INK2, lw=1.4, label="spurious replan (method colour)"),
       mpl.lines.Line2D([], [], color=INK, marker="^", lw=0, ms=3.5, label="missed replan")]
ax.legend(handles=leg, loc="upper center", bbox_to_anchor=(0.45, -0.32), ncol=3)
ax.set_title(f"Plan changes over a {n}-turn conversation ({long_s.removeprefix('long-')})")
save(fig, "fig3_replan_timeline")


# ---------- Figure 4: what the repairs are (small multiples) ----------
KINDS = ["dropped or missed item", "wrong amount", "one-off purchase stored", "spurious item", "wrong scalar",
         "wrong need/want label"]
fig, axes = plt.subplots(2, 3, figsize=(TEXTWIDTH, 2.7), sharey=True, gridspec_kw={"wspace": 0.22, "hspace": 0.75})
axes = axes.ravel()
KIND_TITLE = {"dropped or missed item": "(a) Item dropped/missed", "wrong amount": "(b) Wrong amount",
              "one-off purchase stored": "(c) One-off kept as plan item",
              "spurious item": "(d) Other spurious item", "wrong scalar": "(e) Wrong balance/retirement",
              "wrong need/want label": "(f) Wrong need/want label"}
kind_summary = {}
for ax, kind in zip(axes, KINDS):
    METRICS[f"k:{kind}"] = (kind, per100(f"new:{kind}"))
    ys = np.arange(len(order))[::-1]
    kind_summary[kind] = {}
    for y, m in zip(ys, order):
        mu, lo, hi = boot_ci(values(f"k:{kind}", m))
        kind_summary[kind][m] = mu
        ax.barh(y, mu, height=0.62, color=COLOR[m], zorder=2)
        ax.plot([lo, hi], [y, y], color=INK, lw=0.8, zorder=3)
    ax.set_title(KIND_TITLE[kind], fontsize=7.5)
    ax.grid(axis="y", visible=False)
    ax.set_xlim(left=0)
    ax.tick_params(axis="y", length=0)
for ax in (axes[0], axes[3]):
    ax.set_yticks(np.arange(len(order))[::-1])
    ax.set_yticklabels([LABEL[m] for m in order])
fig.supxlabel("repair events per 100 turns", fontsize=7.5, y=0.0)
save(fig, "fig4_repair_types")


# ---------- Figure 5: which updates succeed (probe heatmap) ----------
OP_FAMILY = {"set_income": "Income stated", "scale_income": "Income changed (raise, cut, end)",
             "remove_income": "Income changed (raise, cut, end)", "set_recurring": "Recurring bill added",
             "change_recurring": "Recurring bill changed", "remove_recurring": "Recurring bill cancelled",
             "add_one_time": "Planned cost added", "change_one_time": "Planned cost changed, paid or dropped",
             "remove_one_time": "Planned cost changed, paid or dropped", "set_goal": "Goal set, changed or dropped",
             "change_goal": "Goal set, changed or dropped", "remove_goal": "Goal set, changed or dropped",
             "set_debt": "Debt stated, changed or paid off", "change_debt": "Debt stated, changed or paid off",
             "remove_debt": "Debt stated, changed or paid off", "set_savings_balance": "Savings balance or deposit",
             "set_savings_target": "Savings target", "set_retirement": "Retirement facts"}
probes = [dict(p, op=OP_FAMILY[p["op"]]) for p in json.loads(ANALYSIS.read_text())["probes"]]
FAMILY = {f: f for f in dict.fromkeys(OP_FAMILY.values())}
fams = [f for f in FAMILY if any(p["op"] == f for p in probes)]
mat = np.full((len(fams), len(METHODS)), np.nan)
counts = {}
for i, f in enumerate(fams):
    for j, m in enumerate(METHODS):
        ps = [p for p in probes if p["op"] == f and p["method"] == m]
        if ps:
            mat[i, j] = 100 * np.mean([p["passed"] for p in ps])
            counts[f] = len(ps)
order_f = np.argsort(np.nanmean(mat, 1))
fig, ax = plt.subplots(figsize=(3.9, 0.21 * len(fams) + 0.9))
cmap = mpl.colors.LinearSegmentedColormap.from_list("seq", ["#cce3fd", "#84b9f3", "#338ced", "#1b64be", "#0e3d7e"])
im = ax.imshow(mat[order_f], cmap=cmap, vmin=0, vmax=100, aspect="auto")
for i, fi in enumerate(order_f):
    for j in range(len(METHODS)):
        v = mat[fi, j]
        if not np.isnan(v):
            ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=6.5, color="white" if v > 55 else INK)
ax.set_yticks(range(len(fams)))
ax.set_yticklabels([f"{FAMILY[fams[i]]} (n={counts[fams[i]]})" for i in order_f], fontsize=6.8)
ax.set_xticks(range(len(METHODS)))
ax.set_xticklabels([LABEL[m].replace(" ", "\n", 1) for m in METHODS], fontsize=6.8)
ax.xaxis.tick_top()
ax.grid(False)
for sp in ax.spines.values():
    sp.set_visible(False)
ax.tick_params(length=0)
cb = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.03)
cb.set_label("% of updates correct at the turn", fontsize=6.8)
cb.outline.set_visible(False)
cb.ax.tick_params(labelsize=6.5, length=0)
save(fig, "fig5_update_success")


# ---------- Figure 6: per-scenario repair events ----------
fig, ax = plt.subplots(figsize=(3.6, 0.22 * len(SCEN) + 0.9))
mat = np.array([[METRICS["repair_events"][1](cases[(s, m)]) if (s, m) in cases else np.nan for m in METHODS]
                for s in SCEN])
cmap_red = mpl.colors.LinearSegmentedColormap.from_list(
    "seq_red", ["#fde0e0", "#f6a5a5", "#ec4647", "#bf2a2b", "#7a1516"])
im = ax.imshow(mat, cmap=cmap_red, aspect="auto", vmin=0)
for i in range(len(SCEN)):
    row_best = np.nanmin(mat[i])
    for j in range(len(METHODS)):
        v = mat[i, j]
        if not np.isnan(v):
            ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=6.5,
                    color="white" if v > np.nanmax(mat) * 0.55 else INK, fontweight="bold" if v == row_best else None)
ax.set_yticks(range(len(SCEN)))
ax.set_yticklabels([f"{s.removeprefix('long-')} ({int(cases[(s, METHODS[0])][0]['n_turns'])})" for s in SCEN],
                   fontsize=6.8)
ax.set_xticks(range(len(METHODS)))
ax.set_xticklabels([LABEL[m].replace(" ", "\n", 1) for m in METHODS], fontsize=6.8)
ax.xaxis.tick_top()
ax.grid(False)
for sp in ax.spines.values():
    sp.set_visible(False)
ax.tick_params(length=0)
cb = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.03)
cb.set_label("repair events per 100 turns", fontsize=6.8)
cb.outline.set_visible(False)
cb.ax.tick_params(labelsize=6.5, length=0)
save(fig, "fig6_per_scenario")


# ---------- Figure 7: cost vs repairs ----------
fig, ax = plt.subplots(figsize=(2.7, 2.1))
for m in METHODS:
    x, y = summary["tokens_per_turn"][m], summary["repair_events"][m]
    ax.plot([x["lo"], x["hi"]], [y["mean"]] * 2, color=INK, lw=0.8)
    ax.plot([x["mean"]] * 2, [y["lo"], y["hi"]], color=INK, lw=0.8)
    ax.scatter(x["mean"], y["mean"], s=46, color=COLOR[m], marker=MARKER[m], edgecolors="white", linewidths=1.2,
               zorder=3)
    dx, dy, ha = {"full_history": (8, 9, "left"), "rolling_summary": (-7, -10, "right"),
                  "transcript_retrieval": (7, 0, "left"), "structured_temporal": (7, -2, "left")}[m]
    ax.annotate(LABEL[m], (x["mean"], y["mean"]), xytext=(dx, dy), textcoords="offset points", fontsize=6.8,
                color=INK, ha=ha, va="center")
ax.set_xlabel("LLM tokens per turn (thousands)")
ax.set_ylabel("repair events / 100 turns")
ax.set_xlim(0, 12.5)
ax.set_ylim(bottom=0)
ax.set_title("Cost vs. repairs")
save(fig, "fig7_cost")

# ---------- Figure 8: gross repair burden = persistent errors + flicker ----------
METRICS["undone"] = ("Repairs undone / 100 turns", per100("repairs_resolved"))
fig, ax = plt.subplots(figsize=(TEXTWIDTH, 1.45))
ys = np.arange(len(order))[::-1]
for y, m in zip(ys, order):
    gross, undone = values("repair_events", m).mean(), values("undone", m).mean()
    net = gross - undone
    ax.barh(y, net, height=0.62, color=COLOR[m], zorder=2)
    ax.barh(y, undone, left=net + 0.8, height=0.62, color=COLOR[m], alpha=0.28, hatch="////", edgecolor=COLOR[m],
            linewidth=0, zorder=2)
    ax.text(net / 2, y, f"{net:.0f}", ha="center", va="center", fontsize=6.8, color="white" if m != "transcript_retrieval" else INK)
    ax.text(net + 0.8 + undone / 2, y, f"{undone:.0f} ({100 * undone / gross:.0f}%)", ha="center", va="center",
            fontsize=6.8, color=INK)
ax.set_yticks(ys)
ax.set_yticklabels([LABEL[m] for m in order])
ax.tick_params(axis="y", length=0)
ax.grid(axis="y", visible=False)
ax.set_xlim(left=0)
ax.set_xlabel("repair events per 100 turns")
leg = [mpl.patches.Patch(color=INK2, label="persistent: still wrong at the end of the conversation"),
       mpl.patches.Patch(facecolor="white", edgecolor=INK2, hatch="////", label="transient: appears, then resolves later (flicker)")]
ax.legend(handles=leg, loc="upper center", bbox_to_anchor=(0.45, -0.38), ncol=2, fontsize=6.8)
ax.set_title("Where the repair burden comes from")
save(fig, "fig8_flicker")

(OUT / "repair_types.json").write_text(json.dumps(kind_summary, indent=1))
print(json.dumps({k: {m: round(v["mean"], 2) for m, v in s.items()} for k, s in summary.items()}, indent=0))
print(json.dumps({k: {m: (round(v["p"], 4), v["wins"]) for m, v in t.items() if isinstance(v, dict)}
                  for k, t in tests.items()}, indent=0))
