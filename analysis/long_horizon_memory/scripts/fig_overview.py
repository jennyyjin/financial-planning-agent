"""Overview figure (graphical abstract) for the long-horizon memory study.

    python fig_overview.py <data_dir> <figures_dir>

Reads turns.csv (from metrics.py) and stats.json (from figures.py) and writes
fig_overview.pdf / .png into <figures_dir>. Panel (a) is a schematic of the task,
panel (b) one real conversation, panel (c) the headline means over all scenarios.
Style (colours, fonts, text width) matches figures.py.
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

DATA, OUT = Path(sys.argv[1]), Path(sys.argv[2])

METHODS = ["structured_temporal", "full_history", "rolling_summary", "transcript_retrieval"]
LABEL = {"structured_temporal": "Structured temporal", "full_history": "Full history",
         "rolling_summary": "Rolling summary", "transcript_retrieval": "Transcript retrieval"}
SHORT = {"structured_temporal": "Structured", "full_history": "Full history",
         "rolling_summary": "Summary", "transcript_retrieval": "Retrieval"}
SEES = {"structured_temporal": "dated ledger of current facts",
        "full_history": "the whole transcript",
        "rolling_summary": "≤400-word running summary",
        "transcript_retrieval": "top-4 past turns (BM25)"}
COLOR = {"structured_temporal": "#257de0", "full_history": "#f47230", "rolling_summary": "#00b894",
         "transcript_retrieval": "#f2a600"}
INK, INK2, GRID, NEUTRAL = "#191919", "#666666", "#e6e6e6", "#9c9c9c"
FILL, EDGE, LIGHT = "#f5f5f5", "#bdbdbd", "#d4d4d4"
TEXTWIDTH = 5.5  # ICLR text width, inches
SCENARIO = "long-10_label_traps"  # similar snapshot error for both methods, very different replanning

mpl.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "font.size": 7, "axes.titlesize": 8, "axes.labelsize": 7, "xtick.labelsize": 6.5, "ytick.labelsize": 6.5,
    "legend.fontsize": 6.5, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
    "text.color": INK, "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "xtick.major.size": 2.5, "ytick.major.size": 2.5, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": False, "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True,
    "axes.titleweight": "bold", "axes.titlelocation": "left", "legend.frameon": False,
    "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.dpi": 300, "figure.dpi": 150,
    "mathtext.fontset": "custom", "mathtext.it": "Arial:italic", "mathtext.rm": "Arial",
})

# ---------- data ----------
stats = json.load(open(OUT / "stats.json"))["summary"]
rows = [r for r in csv.DictReader(open(DATA / "turns.csv")) if r["scenario"] == SCENARIO]
trace = {m: [r for r in rows if r["method"] == m] for m in ("structured_temporal", "full_history")}
n_turns = len(trace["structured_temporal"])
n_scen = len(json.load(open(OUT / "stats.json"))["scenarios"])
n_total = len(list(csv.DictReader(open(DATA / "turns.csv")))) // len(METHODS)


def col(rs, k):
    return np.array([float(r[k]) for r in rs])


# ---------- layout (explicit positions, figure fractions) ----------
FIG_H = 3.55
fig = plt.figure(figsize=(TEXTWIDTH, FIG_H))
ax_a = fig.add_axes([0.0, 0.595, 1.0, 0.355])
ax_b1 = fig.add_axes([0.105, 0.315, 0.455, 0.165])
ax_b2 = fig.add_axes([0.105, 0.065, 0.455, 0.175])
ax_c = [fig.add_axes([0.715 + i * 0.097, 0.125, 0.08, 0.30]) for i in range(3)]


def panel_title(x, y, text):
    fig.text(x, y, text, fontsize=8, weight="bold", ha="left", va="baseline")


panel_title(0.0, 0.975, "(a) After every message, an LLM rebuilds the financial profile, and the plan is recomputed")
panel_title(0.0, 0.525, "(b) One conversation: similar error, far more churn")
panel_title(0.615, 0.525, f"(c) All {n_scen} conversations ({n_total} turns)")

# ---------- (a) schematic ----------
W = 110
H = W * (0.355 * FIG_H) / TEXTWIDTH  # equal aspect: 1 unit is the same length on both axes
ax_a.set_xlim(0, W)
ax_a.set_ylim(0, H)
ax_a.axis("off")
MID = 11.6  # y of the pipeline's arrows


def box(x, y, w, h, fc=FILL, ec=EDGE, lw=0.6, r=1.2):
    ax_a.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                                  fc=fc, ec=ec, lw=lw))


def arrow(x0, x1, y=MID):
    ax_a.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle="-|>", mutation_scale=6, color=INK2,
                                   lw=0.8, shrinkA=0, shrinkB=0))


def header(x, text):
    ax_a.text(x, H - 1.2, text, fontsize=6.3, color=INK2, va="center")


# messages (verbatim from scenario 03)
header(0.3, "User's diary, 47–147 turns")
msgs = ["“GOT A RAISE. 4%!!!”", "“Celebrated the raise at Nopa, $146.”", "“Equinox raised dues to $285.”"]
for i, m in enumerate(msgs):
    y = 16.8 - i * 5.0
    box(0.3, y, 24.6, 3.9, fc="#ffffff", r=1.5)
    ax_a.text(1.1, y + 1.95, m, fontsize=5.4, va="center", style="italic")
for k in range(3):
    ax_a.plot(12.4, 4.6 - k * 1.0, "o", ms=1.2, color=INK2)

# memory methods: the independent variable
mx, mw = 28.4, 25.0
arrow(25.2, mx - 0.4)
header(mx, "Memory: what the extractor sees")
for i, m in enumerate(METHODS):
    y = 17.6 - i * 4.6
    box(mx, y, mw, 3.95, fc="#ffffff", ec=COLOR[m], lw=1.3 if i == 0 else 0.6, r=1.0)
    ax_a.plot(mx + 1.5, y + 1.98, "o", ms=3.8, color=COLOR[m], mec="white", mew=0.5)
    ax_a.text(mx + 2.9, y + 2.75, LABEL[m], fontsize=6.1, va="center", weight="bold")
    ax_a.text(mx + 2.9, y + 1.05, SEES[m], fontsize=5.5, va="center", color=INK2)
ax_a.text(mx + mw / 2, 2.2, "each also sees the latest message", fontsize=5.5, color=INK2, ha="center",
          va="center")

# extractor -> profile -> planner
stages = [(57.4, 13.6, "LLM extractor", "gpt-4o-mini,\ntemperature 0"),
          (74.0, 15.6, "Profile $P_t$", "income, expenses,\ngoals, debts, savings"),
          (92.6, 17.2, "Planner $\\pi$", "deterministic:\n3 budgets + verdicts")]
sy, sh = 7.6, 8.0
arrow(mx + mw + 0.4, stages[0][0] - 0.4)
for j, (x, w, head_, sub) in enumerate(stages):
    box(x, sy, w, sh)
    ax_a.text(x + w / 2, sy + sh - 1.9, head_, fontsize=6.3, ha="center", va="center", weight="bold")
    ax_a.text(x + w / 2, sy + 2.7, sub, fontsize=5.5, ha="center", va="center", color=INK2, linespacing=1.15)
    if j < len(stages) - 1:
        arrow(x + w + 0.4, stages[j + 1][0] - 0.4)
header(57.4, "Every number comes from the profile, so profile errors become plan errors")

# what is measured, against the replayed ground truth
ax_a.plot([57.4, 109.8], [5.9, 5.9], color=EDGE, lw=0.6)
notes = ["Truth $T_t$: replayed from hand-annotated operations, no LLM judge",
         "Repair: an edit the user must make so that $P_t = T_t$",
         "Spurious replan: $\\pi(P_t) \\neq \\pi(P_{t-1})$ although the true plan did not change"]
for k, n in enumerate(notes):
    ax_a.text(57.4, 4.3 - k * 1.75, n, fontsize=5.5, va="center", color=INK if k else INK2)

# ---------- (b) one conversation ----------
t = np.arange(1, n_turns + 1)
handles = []
for m in ("full_history", "structured_temporal"):
    o = col(trace[m], "outstanding")
    (h,) = ax_b1.step(t, o, where="mid", color=COLOR[m], lw=1.4 if m == "structured_temporal" else 1.1,
                      label=f"{SHORT[m]}: mean {o.mean():.1f}")
    handles.append(h)
ax_b1.legend(handles=handles[::-1], loc="upper left", handlelength=1.4, borderaxespad=0.1, labelspacing=0.3,
             fontsize=5.8)
ax_b1.set_xlim(0.5, n_turns + 0.5)
ax_b1.set_ylim(0, 19)
ax_b1.set_yticks([0, 10])
ax_b1.set_ylabel("outstanding\nrepairs", fontsize=6.2, linespacing=1.05)
ax_b1.grid(axis="y")
ax_b1.tick_params(labelbottom=False)
ax_b1.text(n_turns + 0.5, 1.2, f"{n_turns} turns, scenario 10", fontsize=5.5, color=INK2, ha="right")

ax_b2.set_title("plan changes: grey = matches a real change, coloured = spurious", fontsize=5.8, color=INK2,
                weight="normal", loc="left", pad=1.5)
lanes = [("True plan", None), (SHORT["structured_temporal"], "structured_temporal"),
         (SHORT["full_history"], "full_history")]
labels = []
for k, (name, m) in enumerate(lanes):
    y = len(lanes) - 1 - k
    if m is None:
        ev = t[col(trace["structured_temporal"], "truth_plan_changed") > 0]
        ax_b2.vlines(ev, y - 0.33, y + 0.33, color=INK, lw=0.9)
        labels.append(f"{name}\n{len(ev)} changes")
        continue
    rs = trace[m]
    changed, spur = col(rs, "pred_plan_changed") > 0, col(rs, "spurious_replan") > 0
    ax_b2.vlines(t[changed & ~spur], y - 0.33, y + 0.33, color=LIGHT, lw=0.9)
    ax_b2.vlines(t[spur], y - 0.33, y + 0.33, color=COLOR[m], lw=1.1)
    labels.append(f"{name}\n{int(spur.sum())} spurious")
ax_b2.set_yticks(range(len(lanes))[::-1])
ax_b2.set_yticklabels(labels, fontsize=5.7, linespacing=1.0)
ax_b2.tick_params(axis="y", length=0, pad=2)
ax_b2.spines["left"].set_visible(False)
ax_b2.set_xlim(0.5, n_turns + 0.5)
ax_b2.set_ylim(-0.55, len(lanes) - 0.45)
ax_b2.set_xlabel("turn", labelpad=0.5, fontsize=6.2)

# ---------- (c) headline over all scenarios ----------
panels = [("repair_events", "repairs\nper 100\nturns"), ("spurious_replans", "spurious\nreplans per\n100 turns"),
          ("outstanding", "outstanding\nrepairs\nper turn")]
ref = "structured_temporal"
for i, (ax, (key, name)) in enumerate(zip(ax_c, panels)):
    vals = [stats[key][m]["mean"] for m in METHODS]
    y = np.arange(len(METHODS))[::-1]
    ax.barh(y, vals, height=0.6, color=[COLOR[m] for m in METHODS], edgecolor="white", lw=0.8)
    for yy, v, m in zip(y, vals, METHODS):
        ax.text(v + max(vals) * 0.05, yy, f"{v:.0f}" if v >= 20 else f"{v:.1f}", fontsize=5.7, va="center",
                weight="bold" if m == ref else "normal")
    ax.set_xlim(0, max(vals) * 1.45)
    ax.set_ylim(-0.55, len(METHODS) - 0.45)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    ax.set_yticks(y)
    ax.tick_params(axis="y", length=0, pad=2)
    ax.set_yticklabels([SHORT[m] for m in METHODS] if i == 0 else [], fontsize=6.0)
    ax.set_xlabel(name, fontsize=5.6, color=INK2, loc="left", labelpad=1, linespacing=1.05)
    others = [stats[key][m]["mean"] for m in METHODS if m != ref]
    lo, hi = min(others) / stats[key][ref]["mean"], max(others) / stats[key][ref]["mean"]
    verdict = f"{lo:.1f}–{hi:.1f}×\nfewer" if key != "outstanding" else "similar\n(n.s.)"
    ax.text(0, len(METHODS) - 0.3, verdict, fontsize=6.3, weight="bold", va="bottom", ha="left",
            linespacing=1.0)

for ext in ("pdf", "png"):
    fig.savefig(OUT / f"fig_overview.{ext}", bbox_inches="tight", pad_inches=0.03)
print("wrote fig_overview")
