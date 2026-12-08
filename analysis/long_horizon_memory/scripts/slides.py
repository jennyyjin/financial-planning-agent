"""16:9 slide figures for the long-horizon memory study.

    python slides.py <data_dir> <out_dir> [--no-titles]

Reads turns.csv (from metrics.py). Every figure is 13.333 x 7.5 in (a full PowerPoint/Keynote/Google
Slides slide, so font sizes are true slide points) and is written as a 600 dpi PNG (8000 x 4500 px)
and a vector PDF. Each slide carries one message, stated in its headline; --no-titles drops the
headline and subtitle so the figure can sit under the deck's own slide title.
Numbers match figures.py: per-scenario rates averaged over scenarios, 95% percentile-bootstrap CIs.
"""

from __future__ import annotations

import csv
import sys
from collections import defaultdict
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, Rectangle

DATA, OUT = Path(sys.argv[1]), Path(sys.argv[2])
TITLES = "--no-titles" not in sys.argv
OUT.mkdir(parents=True, exist_ok=True)
RNG = np.random.default_rng(0)

METHODS = ["structured_temporal", "full_history", "rolling_summary", "transcript_retrieval"]
LABEL = {"structured_temporal": "Structured temporal", "full_history": "Full history",
         "rolling_summary": "Rolling summary", "transcript_retrieval": "Transcript retrieval"}
COLOR = {"structured_temporal": "#257de0", "full_history": "#f47230", "rolling_summary": "#00b894",
         "transcript_retrieval": "#f2a600"}
MARKER = {"structured_temporal": "o", "full_history": "s", "rolling_summary": "^", "transcript_retrieval": "D"}
INK, INK2, INK3, GRID, NEUTRAL, SURFACE = "#191919", "#5c5c5c", "#8a8a8a", "#ebebeb", "#b4b4b4", "#ffffff"
W, H = 40 / 3, 7.5  # 8000 x 4500 px at 600 dpi
LEFT, RIGHT, BOTTOM = 0.05, 0.96, 0.11
TOP = 0.76 if TITLES else 0.92

mpl.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"],
    "font.size": 18, "axes.labelsize": 18, "xtick.labelsize": 17, "ytick.labelsize": 17, "legend.fontsize": 17,
    "axes.edgecolor": INK3, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK,
    "text.color": INK, "axes.linewidth": 1.0, "xtick.major.width": 1.0, "ytick.major.width": 1.0,
    "xtick.major.size": 5, "ytick.major.size": 0, "xtick.major.pad": 8, "ytick.major.pad": 12,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": False, "grid.color": GRID,
    "grid.linewidth": 1.0, "axes.axisbelow": True, "legend.frameon": False,
    "pdf.fonttype": 42, "ps.fonttype": 42, "figure.facecolor": SURFACE, "axes.facecolor": SURFACE,
})


def new_slide(title, subtitle=None, **kw):
    fig = plt.figure(figsize=(W, H), dpi=600)
    if TITLES:
        fig.text(LEFT, 0.90, title, fontsize=30, fontweight="bold", va="baseline", color=INK)
        if subtitle:
            fig.text(LEFT, 0.84, subtitle, fontsize=19, va="baseline", color=INK2)
    return fig


def save(fig, name):
    fig.savefig(OUT / f"{name}.png", dpi=600)
    fig.savefig(OUT / f"{name}.pdf")
    plt.close(fig)
    print("wrote", name)


# ---------- data (same definitions as figures.py) ----------
rows = list(csv.DictReader(open(DATA / "turns.csv")))
NUM = [k for k in rows[0] if k not in ("scenario", "method", "event", "status", "expected_status")]
for r in rows:
    for k in NUM:
        r[k] = float(r[k]) if r[k] not in ("", "None") else np.nan
cases = defaultdict(list)
for r in rows:
    cases[(r["scenario"], r["method"])].append(r)
SCEN = sorted({s for s, _ in cases})


def per100(col):
    return lambda rs: 100 * np.nansum([r[col] for r in rs]) / len(rs)


def tokens(rs):
    return np.nanmean([r["prompt_tokens"] + r["completion_tokens"] for r in rs]) / 1000


def vals(fn, m):
    return np.array([fn(cases[(s, m)]) for s in SCEN if (s, m) in cases])


def boot(x, n=10_000):
    x = np.asarray(x, float)
    means = x[RNG.integers(0, len(x), (n, len(x)))].mean(1)
    return float(x.mean()), float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))


REPAIRS = {m: boot(vals(per100("repair_events"), m)) for m in METHODS}
REPLANS = {m: boot(vals(per100("spurious_replan"), m)) for m in METHODS}
TOKENS = {m: boot(vals(tokens, m)) for m in METHODS}
UNDONE = {m: vals(per100("repairs_resolved"), m).mean() for m in METHODS}
REF = "structured_temporal"


def rbar(ax, y, w, h, color, radius_in=0.07, **kw):
    """Horizontal bar, square at the baseline, rounded at the data end. Axes limits must be final."""
    fig = ax.figure
    bb = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    x0, x1 = ax.get_xlim()
    y0, y1 = ax.get_ylim()
    rx = radius_in * (x1 - x0) / bb.width
    ry = radius_in * abs(y1 - y0) / bb.height
    r = min(rx, w / 2)
    ax.add_patch(FancyBboxPatch((0, y - h / 2), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                                mutation_aspect=ry / rx, facecolor=color, edgecolor="none", **kw))
    ax.add_patch(Rectangle((0, y - h / 2), min(w, r * 1.05), h, facecolor=color, edgecolor="none", **kw))


def strip_axes(ax, keep_left=False):
    for side in ("top", "right", "bottom") + (() if keep_left else ("left",)):
        ax.spines[side].set_visible(False)


def repel(ys, gap):
    """Spread label positions so neighbours are at least `gap` apart, keeping order and mean position."""
    order = np.argsort(ys)
    pos = np.array(ys, float)[order]
    for _ in range(200):
        moved = False
        for i in range(1, len(pos)):
            d = pos[i] - pos[i - 1]
            if d < gap:
                shift = (gap - d) / 2
                pos[i - 1] -= shift
                pos[i] += shift
                moved = True
        if not moved:
            break
    out = np.empty_like(pos)
    out[order] = pos
    return out


def bar_panel(ax, data, xmax, unit_note):
    ys = np.arange(len(METHODS))[::-1]
    ax.set_xlim(0, xmax)
    ax.set_ylim(-0.6, len(METHODS) - 0.4)
    for y, m in zip(ys, METHODS):
        mu, lo, hi = data[m]
        rbar(ax, y, mu, 0.58, COLOR[m], zorder=2)
        ax.plot([lo, hi], [y, y], color=INK, lw=1.6, zorder=3, solid_capstyle="round")
        ax.plot([lo, lo], [y - 0.09, y + 0.09], color=INK, lw=1.6, zorder=3)
        ax.plot([hi, hi], [y - 0.09, y + 0.09], color=INK, lw=1.6, zorder=3)
        txt = f"{mu:.1f}" if mu < 10 else f"{mu:.0f}"
        t = ax.text(hi + xmax * 0.025, y, txt, va="center", fontsize=22, fontweight="bold", color=INK)
        if m != REF:
            ext = t.get_window_extent(ax.figure.canvas.get_renderer())
            x_end = ax.transData.inverted().transform((ext.x1, 0))[0]
            ax.text(x_end + xmax * 0.02, y, f"{mu / data[REF][0]:.1f}×", va="center", fontsize=18, color=INK3)
    ax.set_yticks(ys)
    ax.set_yticklabels([LABEL[m] for m in METHODS])
    ax.set_xticks([])
    strip_axes(ax)
    ax.text(0, -0.95, unit_note, fontsize=16, color=INK3, va="top", transform=ax.transData)


# ---------- Slide 1: the headline ----------
fig = new_slide("Structured memory needs the fewest repairs and replans",
                "Mean over 10 long conversations (47–147 turns); whiskers are 95% CIs; × = relative to structured")
gap = 0.07
ax1 = fig.add_axes([0.20, BOTTOM - 0.03, 0.32, TOP - BOTTOM - 0.06])
ax2 = fig.add_axes([0.63, BOTTOM - 0.03, 0.32, TOP - BOTTOM - 0.06])
bar_panel(ax1, REPAIRS, 225, "")
bar_panel(ax2, REPLANS, 78, "")
ax2.set_yticklabels([])
for ax, head in ((ax1, "Repair events per 100 turns"), (ax2, "Spurious replans per 100 turns")):
    ax.text(0, len(METHODS) - 0.25, head, fontsize=20, fontweight="bold", color=INK2, va="bottom")
save(fig, "slide1_headline")


# ---------- Slide 2: same accuracy, very different churn ----------
GRIDX = np.linspace(0, 1, 41)


def curve(m, fn):
    per = []
    for s in SCEN:
        rs = cases.get((s, m))
        if not rs:
            continue
        x = np.array([r["turn"] / r["n_turns"] for r in rs])
        if fn == "cum":
            y = 100 * np.cumsum([r["repair_events"] for r in rs]) / rs[0]["n_turns"]
        else:
            y = np.array([r["outstanding"] for r in rs])
        per.append(np.interp(GRIDX, np.r_[0, x], np.r_[0, y]))
    per = np.array(per)
    means = per[RNG.integers(0, len(per), (4000, len(per)))].mean(1)
    return per.mean(0), np.percentile(means, 2.5, 0), np.percentile(means, 97.5, 0)


fig = new_slide("Equally accurate at any moment, very different churn",
                "Other methods rebuild the profile from text every turn, so correct facts keep breaking and reappearing")
panels = [("out", "Errors outstanding right now", 22, [0, 10, 20]),
          ("cum", "Repair events so far, per 100 turns", 150, [0, 50, 100, 150])]
pw = 0.355
for k, (fn, head, ymax, yt) in enumerate(panels):
    ax = fig.add_axes([0.075 + k * (pw + 0.13), BOTTOM + 0.04, pw, TOP - BOTTOM - 0.16])
    ends = {}
    for m in METHODS:
        mu, lo, hi = curve(m, fn)
        ax.fill_between(GRIDX, lo, hi, color=COLOR[m], alpha=0.13, linewidth=0)
        ax.plot(GRIDX, mu, color=COLOR[m], lw=3.2, solid_capstyle="round", zorder=3 if m == REF else 2)
        ends[m] = mu[-1]
    ax.set_xlim(0, 1)
    ax.set_ylim(0, ymax)
    ax.set_yticks(yt)
    ax.tick_params(axis="y", colors=INK2, labelsize=16)
    ax.yaxis.grid(True)
    ax.spines["left"].set_visible(False)
    ax.set_xticks([0, 0.5, 1])
    ax.set_xticklabels(["start", "middle", "end"])
    ax.text(0, ymax * 1.06, head, fontsize=20, fontweight="bold", color=INK2, va="bottom")
    lab = repel([ends[m] for m in METHODS], ymax * 0.085)
    for m, y in zip(METHODS, lab):
        ax.text(1.025, y, f"{ends[m]:.0f}", fontsize=19, fontweight="bold", color=INK, va="center",
                transform=ax.get_yaxis_transform())
handles = [mpl.lines.Line2D([], [], color=COLOR[m], lw=4, label=LABEL[m]) for m in METHODS]
fig.legend(handles=handles, loc="lower center", ncol=4, bbox_to_anchor=(0.5, 0.005), handlelength=1.5,
           columnspacing=2.2, fontsize=18)
save(fig, "slide2_accuracy_vs_churn")


# ---------- Slide 3: the extra repairs are flicker ----------
fig = new_slide("The extra repairs are flicker, not lasting errors",
                "Repair events per 100 turns, split by whether the error is still there at the end of the conversation")
ax = fig.add_axes([0.20, BOTTOM + 0.10, 0.76, TOP - BOTTOM - 0.12])
ys = np.arange(len(METHODS))[::-1]
xmax = 200
ax.set_xlim(0, xmax)
ax.set_ylim(-0.6, len(METHODS) - 0.4)
for y, m in zip(ys, METHODS):
    gross = REPAIRS[m][0]
    undone = UNDONE[m]
    net = gross - undone
    ax.barh(y, net, height=0.58, color=COLOR[m], zorder=2)
    left = net + 1.2
    rbar_ax = ax
    # transient segment: pale tint of the method colour + hatch, rounded at the data end
    tint = mpl.colors.to_rgba(COLOR[m], 0.25)
    p = FancyBboxPatch((left, y - 0.29), undone, 0.58, boxstyle="round,pad=0,rounding_size=2.0",
                       mutation_aspect=0.58 / 9.5, facecolor=tint, edgecolor=COLOR[m], hatch="///", lw=0, zorder=2)
    ax.add_patch(p)
    ax.text(net / 2, y, f"{net:.0f}", ha="center", va="center", fontsize=19, fontweight="bold",
            color="white" if m in ("structured_temporal", "full_history") else INK)
    ax.text(left + undone + 2, y, f"{undone:.0f} transient ({100 * undone / gross:.0f}%)", va="center",
            fontsize=19, color=INK)
ax.set_yticks(ys)
ax.set_yticklabels([LABEL[m] for m in METHODS])
ax.set_xticks([])
strip_axes(ax)
leg = [mpl.patches.Patch(facecolor=INK2, label="persistent: still wrong at the end"),
       mpl.patches.Patch(facecolor=mpl.colors.to_rgba(INK2, 0.2), edgecolor=INK2, hatch="///", lw=0,
                         label="transient: appears, then resolves later")]
fig.legend(handles=leg, loc="lower center", ncol=2, bbox_to_anchor=(0.5, 0.03), handlelength=1.6,
           columnspacing=3, fontsize=18)
save(fig, "slide3_flicker")


# ---------- Slide 4: replanning timeline, longest conversation ----------
long_s = max(SCEN, key=lambda s: cases[(s, METHODS[0])][0]["n_turns"])
truth_rs = cases[(long_s, METHODS[0])]
n = int(truth_rs[0]["n_turns"])
n_real = int(sum(r["truth_plan_changed"] for r in truth_rs))
fig = new_slide("Structured memory rarely replans for nothing",
                f"Longest conversation ({n} turns). Each tick is a turn where the plan changed; "
                "coloured = spurious")
ax = fig.add_axes([0.19, BOTTOM + 0.09, 0.63, TOP - BOTTOM - 0.10])
rowh = 0.30
ax.vlines([r["turn"] for r in truth_rs if r["truth_plan_changed"]], len(METHODS) - rowh, len(METHODS) + rowh,
          color=INK, lw=2.4)
ax.text(n + 4, len(METHODS), f"{n_real}", va="center", fontsize=22, fontweight="bold", color=INK)
ax.text(n + 4 + 0.055 * n * 1.3, len(METHODS), "real", va="center", fontsize=18, color=INK2)
for i, m in enumerate(METHODS):
    y = len(METHODS) - 1 - i
    rs = cases[(long_s, m)]
    nec = [r["turn"] for r in rs if r["pred_plan_changed"] and r["truth_plan_changed"]]
    spur = [r["turn"] for r in rs if r["spurious_replan"]]
    ax.vlines(nec, y - rowh, y + rowh, color=NEUTRAL, lw=2.4)
    ax.vlines(spur, y - rowh, y + rowh, color=COLOR[m], lw=2.4)
    ax.text(n + 4, y, f"{len(spur)}", va="center", fontsize=22, fontweight="bold", color=INK)
    ax.text(n + 4 + 0.055 * n * (len(str(len(spur))) / 2 + 0.3), y, "spurious", va="center", fontsize=18,
            color=INK2)
ax.set_yticks(range(len(METHODS) + 1))
ax.set_yticklabels([LABEL[m] for m in METHODS][::-1] + ["Ground truth"])
ax.set_xlim(0.5, n + 0.5)
ax.set_ylim(-0.6, len(METHODS) + 0.6)
ax.set_xticks([1, 50, 100, n])
ax.tick_params(axis="x", labelsize=16, colors=INK2)
ax.set_xlabel("turn", fontsize=17, color=INK2, labelpad=4)
ax.spines["left"].set_visible(False)
leg = [mpl.lines.Line2D([], [], color=NEUTRAL, lw=4, label="replan matching a real change"),
       mpl.lines.Line2D([], [], color=INK2, lw=4, label="spurious replan (method colour)")]
fig.legend(handles=leg, loc="lower center", ncol=2, bbox_to_anchor=(0.5, 0.005), handlelength=1.3,
           columnspacing=3, fontsize=17)
save(fig, "slide4_replan_timeline")


# ---------- Slide 5: every scenario ----------
mat = np.array([[per100("repair_events")(cases[(s, m)]) for m in METHODS] for s in SCEN])
best = sum(np.argmin(r) == 0 or r[0] == r.min() for r in mat)
fig = new_slide(f"Fewest repairs in {best} of {len(SCEN)} conversations",
                "Repair events per 100 turns in each conversation; darker red = more repairs; bold = lowest in the row")
cmap_red = mpl.colors.LinearSegmentedColormap.from_list(
    "seq_red", ["#fde0e0", "#f6a5a5", "#ec4647", "#bf2a2b", "#7a1516"])
ax = fig.add_axes([0.30, BOTTOM - 0.06, 0.64, TOP - BOTTOM - 0.02])
ax.imshow(mat, cmap=cmap_red, aspect="auto", vmin=0, vmax=mat.max())
for i in range(len(SCEN)):
    for j in range(len(METHODS)):
        v = mat[i, j]
        ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=17,
                color="white" if v > mat.max() * 0.55 else INK, fontweight="bold" if v == mat[i].min() else None)
for x in np.arange(0.5, len(METHODS) - 0.5):
    ax.axvline(x, color=SURFACE, lw=3)
for y in np.arange(0.5, len(SCEN) - 0.5):
    ax.axhline(y, color=SURFACE, lw=3)
names = [s.removeprefix("long-").split("_", 1) for s in SCEN]
ax.set_yticks(range(len(SCEN)))
ax.set_yticklabels([f"{b.replace('_', ' ')}  ({int(cases[(s, METHODS[0])][0]['n_turns'])} turns)"
                    for s, (a, b) in zip(SCEN, names)], fontsize=16)
ax.set_xticks(range(len(METHODS)))
ax.set_xticklabels([LABEL[m].replace(" ", "\n", 1) for m in METHODS], fontsize=16)
ax.xaxis.tick_top()
ax.tick_params(length=0)
for sp in ax.spines.values():
    sp.set_visible(False)
save(fig, "slide5_per_conversation")


# ---------- Slide 6: cost ----------
fig = new_slide("Fewest repairs at a mid-range token cost",
                "Mean LLM tokens per turn vs. repair events per 100 turns; crosshairs are 95% CIs")
ax = fig.add_axes([0.10, BOTTOM + 0.02, 0.84, TOP - BOTTOM - 0.06])
for m in METHODS:
    x, y = TOKENS[m], REPAIRS[m]
    ax.plot([x[1], x[2]], [y[0]] * 2, color=INK3, lw=1.6, zorder=2)
    ax.plot([x[0]] * 2, [y[1], y[2]], color=INK3, lw=1.6, zorder=2)
    ax.scatter(x[0], y[0], s=420, color=COLOR[m], marker=MARKER[m], edgecolors=SURFACE, linewidths=2.5, zorder=3)
    dx, dy, ha = {"full_history": (18, 16, "left"), "rolling_summary": (-18, -20, "right"),
                  "transcript_retrieval": (18, 0, "left"), "structured_temporal": (18, -4, "left")}[m]
    ax.annotate(LABEL[m], (x[0], y[0]), xytext=(dx, dy), textcoords="offset points", fontsize=19,
                fontweight="bold" if m == REF else None, color=INK, ha=ha, va="center")
ax.set_xlim(0, 12.5)
ax.set_ylim(0, 175)
ax.set_xticks([0, 4, 8, 12])
ax.set_yticks([0, 50, 100, 150])
ax.tick_params(axis="both", colors=INK2, labelsize=16)
ax.yaxis.grid(True)
ax.spines["left"].set_visible(False)
ax.set_xlabel("thousand LLM tokens per turn", fontsize=17, color=INK2)
ax.text(0, 182, "repair events per 100 turns", fontsize=17, color=INK2, va="bottom")
save(fig, "slide6_cost")
