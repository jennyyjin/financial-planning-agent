"""16:9 slide figures for RQ1 (plan validity by memory method), in the same style as slides.py.

    python slides_rq1.py <rq1_dir> <out_dir> [--no-titles]

Reads rq1.json (from rq1_validity.py). Writes slide7-slide10 as 600 dpi PNG (8000 x 4500 px) and vector PDF.
Each slide carries one message, stated in its headline; --no-titles drops headline and subtitle.
Bars are means over the 10 scenarios with 95% bootstrap CIs; * p<0.05, ** p<0.01, exact Wilcoxon signed-rank
against structured temporal over the paired scenarios.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, Rectangle

DATA, OUT = Path(sys.argv[1]), Path(sys.argv[2])
TITLES = "--no-titles" not in sys.argv
OUT.mkdir(parents=True, exist_ok=True)

METHODS = ["structured_temporal", "full_history", "rolling_summary", "transcript_retrieval"]
LABEL = {"structured_temporal": "Structured temporal", "full_history": "Full history",
         "rolling_summary": "Rolling summary", "transcript_retrieval": "Transcript retrieval"}
COLOR = {"structured_temporal": "#257de0", "full_history": "#f47230", "rolling_summary": "#00b894",
         "transcript_retrieval": "#f2a600"}
INK, INK2, INK3, GRID, NEUTRAL, SURFACE = "#191919", "#5c5c5c", "#8a8a8a", "#ebebeb", "#b4b4b4", "#ffffff"
W, H = 40 / 3, 7.5
LEFT, BOTTOM = 0.05, 0.11
TOP = 0.76 if TITLES else 0.92
REF = "structured_temporal"

mpl.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"],
    "font.size": 18, "axes.labelsize": 18, "xtick.labelsize": 17, "ytick.labelsize": 17, "legend.fontsize": 17,
    "axes.edgecolor": INK3, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK,
    "text.color": INK, "axes.linewidth": 1.0, "ytick.major.size": 0, "ytick.major.pad": 12,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": False, "legend.frameon": False,
    "pdf.fonttype": 42, "ps.fonttype": 42, "figure.facecolor": SURFACE, "axes.facecolor": SURFACE,
})

R = json.loads((DATA / "rq1.json").read_text())
M = R["metrics"]
COUNTS = R["counts"]


def new_slide(title, subtitle=None):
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


def stars(p):
    return "" if p is None else "**" if p < 0.01 else "*" if p < 0.05 else ""


def rbar(ax, y, x0, w, h, color, radius_in=0.07, round_start=False, **kw):
    """Horizontal bar from x0, rounded at the data end (and at the start if round_start). Limits must be final."""
    if w <= 0:
        return
    fig = ax.figure
    bb = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    (a, b), (c, d) = ax.get_xlim(), ax.get_ylim()
    rx, ry = radius_in * (b - a) / bb.width, radius_in * abs(d - c) / bb.height
    r = min(rx, w / 2)
    ax.add_patch(FancyBboxPatch((x0, y - h / 2), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                                mutation_aspect=ry / rx, facecolor=color, edgecolor="none", **kw))
    if not round_start:
        ax.add_patch(Rectangle((x0, y - h / 2), min(w, r * 1.05), h, facecolor=color, edgecolor="none", **kw))


def strip(ax):
    for side in ("top", "right", "bottom", "left"):
        ax.spines[side].set_visible(False)


def validity_panel(ax, key, head, show_labels, xmax=100):
    e = M[key]["methods"]
    ys = np.arange(len(METHODS))[::-1]
    ax.set_xlim(0, xmax)
    ax.set_ylim(-0.6, len(METHODS) - 0.4)
    for y, m in zip(ys, METHODS):
        x = e[m]
        rbar(ax, y, 0, x["mean"], 0.58, COLOR[m], zorder=2)
        ax.plot([x["lo"], x["hi"]], [y, y], color=INK, lw=1.6, zorder=3, solid_capstyle="round")
        for v in (x["lo"], x["hi"]):
            ax.plot([v, v], [y - 0.09, y + 0.09], color=INK, lw=1.6, zorder=3)
        ax.text(x["hi"] + xmax * 0.03, y, f"{x['mean']:.0f}{stars(x.get('p_vs_structured'))}", va="center",
                fontsize=22, fontweight="bold", color=INK)
    ax.set_yticks(ys)
    ax.set_yticklabels([LABEL[m] for m in METHODS] if show_labels else [])
    ax.set_xticks([])
    strip(ax)
    ax.text(0, len(METHODS) - 0.25, head, fontsize=20, fontweight="bold", color=INK2, va="bottom")


SIG_NOTE = "* p<0.05, ** p<0.01 vs. structured (exact Wilcoxon, 10 paired conversations); whiskers are 95% CIs"


def footnote(fig, text=SIG_NOTE):
    fig.text(LEFT, 0.03, text, fontsize=15, color=INK3, va="bottom")


# ---------- Slide 7: validity at three strictness levels ----------
fig = new_slide("Only transcript retrieval loses plan validity",
                "% of turns whose plan matches the true plan; the other three methods are statistically tied")
panels = [("valid_strict", "Every check right", "amounts within 2% too"),
          ("valid_decision", "Every decision right", "feasibility, goals, retirement"),
          ("valid_headline", "Headline right", "recommended budget + status")]
pw, x0 = 0.205, 0.215
for k, (key, head, sub) in enumerate(panels):
    ax = fig.add_axes([x0 + k * (pw + 0.055), BOTTOM + 0.02, pw, TOP - BOTTOM - 0.10])
    validity_panel(ax, key, head, show_labels=(k == 0), xmax=118)
    ax.text(0, len(METHODS) - 0.62, sub, fontsize=16, color=INK3, va="bottom")
footnote(fig)
save(fig, "slide7_validity_levels")


# ---------- Slide 8: when facts change ----------
n_change = COUNTS["change_turns"]
fig = new_slide("When the user's facts change, the same picture holds",
                f"% of the {n_change} turns where the true plan changed whose new plan is valid")
for k, (key, head, sub) in enumerate([("valid_decision_change", "Every decision right", "feasibility, goals, retirement"),
                                      ("valid_headline_change", "Headline right", "recommended budget + status")]):
    ax = fig.add_axes([0.215 + k * 0.40, BOTTOM + 0.02, 0.32, TOP - BOTTOM - 0.10])
    validity_panel(ax, key, head, show_labels=(k == 0), xmax=115)
    ax.text(0, len(METHODS) - 0.62, sub, fontsize=16, color=INK3, va="bottom")
footnote(fig)
save(fig, "slide8_validity_on_change")


# ---------- Slide 9: what happens to an update ----------
n_probes = COUNTS["probes_with_previous_value"][REF]
fig = new_slide("Structured memory applies updates more reliably",
                f"What the profile holds right after an update to an existing fact ({n_probes} updates per method)")
ax = fig.add_axes([0.20, BOTTOM + 0.12, 0.62, TOP - BOTTOM - 0.14])
ys = np.arange(len(METHODS))[::-1]
ax.set_xlim(0, 100)
ax.set_ylim(-0.6, len(METHODS) - 0.4)
GAP = 0.45  # 2px-ish surface gap between segments, in % units
for y, m in zip(ys, METHODS):
    ok = M["probe_passed"]["methods"][m]
    st = M["probe_stale"]["methods"][m]
    other = 100 - ok["mean"] - st["mean"]
    tint = mpl.colors.to_rgba(COLOR[m], 0.28)
    rbar(ax, y, 0, ok["mean"] - GAP, 0.58, COLOR[m], zorder=2)
    a = ok["mean"] + GAP
    ax.add_patch(Rectangle((a, y - 0.29), max(st["mean"] - 2 * GAP, 0.01), 0.58, facecolor=tint,
                           edgecolor=COLOR[m], hatch="///", lw=0, zorder=2))
    b = ok["mean"] + st["mean"] + GAP
    rbar(ax, y, b, 100 - b, 0.58, GRID, zorder=2, round_start=True)
    ax.text(ok["mean"] / 2, y, f"{ok['mean']:.0f}%{stars(ok.get('p_vs_structured'))}", ha="center", va="center",
            fontsize=20, fontweight="bold", color="white" if m in ("structured_temporal", "full_history") else INK)
    ax.text(101.5, y, f"{st['mean']:.1f}% stale{stars(st.get('p_vs_structured'))}", va="center", fontsize=19,
            fontweight="bold" if m == REF else None, color=INK)
ax.set_yticks(ys)
ax.set_yticklabels([LABEL[m] for m in METHODS])
ax.set_xticks([])
strip(ax)
leg = [mpl.patches.Patch(facecolor=INK2, label="applied correctly"),
       mpl.patches.Patch(facecolor=mpl.colors.to_rgba(INK2, 0.25), edgecolor=INK2, hatch="///", lw=0,
                         label="still the old value (stale)"),
       mpl.patches.Patch(facecolor=GRID, label="other error (dropped or wrong value)")]
fig.legend(handles=leg, loc="lower center", ncol=3, bbox_to_anchor=(0.5, 0.075), handlelength=1.6,
           columnspacing=2.6, fontsize=17)
p_fh, p_rs = (M["probe_stale"]["methods"][m]["p_vs_structured"] for m in ("full_history", "rolling_summary"))
footnote(fig, f"* p<0.05 vs. structured (exact Wilcoxon, 10 conversations). Stale vs. full history p={p_fh:.2f}, "
              f"vs. rolling summary p={p_rs:.2f}.\nRetrieval is rarely stale only because it drops facts instead.")
save(fig, "slide9_update_outcomes")


# ---------- Slide 10: false alarms ----------
n_risk = COUNTS["truly_at_risk_turns"]
n_risk_scen = M["infeasible_recall"]["n_paired"]
fig = new_slide("Transcript retrieval raises false alarms",
                "% of turns where the plan says the user is at risk although the true plan does not")
ax = fig.add_axes([0.215, BOTTOM + 0.04, 0.55, TOP - BOTTOM - 0.10])
e = M["infeasible_false_alarm"]["methods"]
xmax = 62
ys = np.arange(len(METHODS))[::-1]
ax.set_xlim(0, xmax)
ax.set_ylim(-0.6, len(METHODS) - 0.4)
for y, m in zip(ys, METHODS):
    x = e[m]
    rbar(ax, y, 0, x["mean"], 0.58, COLOR[m], zorder=2)
    ax.plot([x["lo"], x["hi"]], [y, y], color=INK, lw=1.6, zorder=3, solid_capstyle="round")
    for v in (x["lo"], x["hi"]):
        ax.plot([v, v], [y - 0.09, y + 0.09], color=INK, lw=1.6, zorder=3)
    ax.text(x["hi"] + xmax * 0.025, y, f"{x['mean']:.1f}%{stars(x.get('p_vs_structured'))}", va="center",
            fontsize=22, fontweight="bold", color=INK)
ax.set_yticks(ys)
ax.set_yticklabels([LABEL[m] for m in METHODS])
ax.set_xticks([])
strip(ax)
fig.text(0.80, BOTTOM + 0.43, "Missed alarms can't\nbe compared", fontsize=18, fontweight="bold", color=INK2,
         va="bottom", linespacing=1.3)
fig.text(0.80, BOTTOM + 0.41, f"Only {n_risk} turns are truly\nat risk, in {n_risk_scen} of the 10\nconversations.",
         fontsize=17, color=INK2, va="top", linespacing=1.3)
footnote(fig)
save(fig, "slide10_false_alarms")
