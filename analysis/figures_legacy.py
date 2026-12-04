"""The correlates figure (rank correlation of each scale with adoption intent), in its original style.

Usage:  python3 analysis/figures_legacy.py <output_dir>

The bar graphs are drawn by figures.py in the style of the paper's introductory figure.
"""
import os
import sys
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Patch, Rectangle

COL, FULL = 3.35, 7.0
INK, INK2, MUTED, GRID = "#0b0b0b", "#52514e", "#8a8983", "#e4e3de"
BLUE_D, BLUE, BLUE_M, BLUE_L = "#184f95", "#2a78d6", "#5598e7", "#9ec5f4"
RED, RED_L, NEUTRAL = "#c8403f", "#eaa29b", "#cfcec8"

plt.rcParams.update({
    "pdf.fonttype": 42, "ps.fonttype": 42, "font.family": "DejaVu Sans", "font.size": 7,
    "axes.edgecolor": MUTED, "axes.linewidth": 0.6, "axes.labelcolor": INK2, "text.color": INK,
    "xtick.color": INK2, "ytick.color": INK, "xtick.major.width": 0.5, "ytick.major.width": 0,
    "xtick.major.size": 2.5, "ytick.major.size": 0, "legend.frameon": False, "figure.dpi": 150,
    "hatch.linewidth": 0.5,
})


def clean(ax, keep=("bottom",)):
    for sp in ["top", "right", "left", "bottom"]:
        ax.spines[sp].set_visible(sp in keep)


def save(fig, out, name):
    fig.savefig(f"{out}/figures/{name}.pdf")
    fig.savefig(f"{out}/figures/{name}.png", dpi=300)
    plt.close(fig)


# ---------------------------------------------------------------------------
def fig_correlates(out):
    """Figure 7: Spearman correlation of each construct with adoption intent."""
    t = pd.read_csv(f"{out}/tables/rq4_adoption_correlates.csv")
    t = t[~t.construct.str.startswith("Item:")].sort_values("rho_with_adoption_scale", ascending=False).reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(COL, 1.55))
    ax.axvline(0, color=MUTED, lw=0.6)
    for i, x in t.iterrows():
        ax.plot([x.ci_low, x.ci_high], [i, i], color=BLUE, lw=1.6, solid_capstyle="round")
        ax.plot(x.rho_with_adoption_scale, i, "o", color=BLUE, ms=5.5, mec="white", mew=1.0)
        ax.text(1.04, i, f"{x.rho_with_adoption_scale:+.2f}".replace("-", "−"), va="center", ha="left", fontsize=7)
    ax.set_yticks(range(len(t)), t.construct)
    ax.set_ylim(len(t) - 0.5, -0.5)
    ax.set_xlim(-1, 1)
    ax.set_xticks([-1, -0.5, 0, 0.5, 1], ["−1", "−0.5", "0", "0.5", "1"])
    ax.set_xlabel("Spearman ρ with adoption intent")
    ax.xaxis.grid(True, color=GRID, lw=0.5)
    ax.set_axisbelow(True)
    clean(ax)
    fig.subplots_adjust(left=0.40, right=0.89, top=0.97, bottom=0.26)
    save(fig, out, "fig7_adoption_correlates")


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(f"{out}/figures", exist_ok=True)
    fig_correlates(out)
    print("figure written to", f"{out}/figures")
