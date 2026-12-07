"""Bar graphs of the paper, sized for one column of a two-column template.

Usage:  python3 analysis/figures.py <output_dir>

Reads <output_dir>/private/*.csv and <output_dir>/tables/*.csv written by
analysis.py and writes vector PDFs and PNG previews to <output_dir>/figures.

Style: the figures follow the introductory data-flow figure of the paper:
Helvetica-style sans-serif text, and its three colour pairs (blue, red and
grey, each as a dark line colour and a pale fill), with fill patterns so the
categories also differ without colour. The correlates figure is drawn by
figures_legacy.py. When pdflatex is installed
the text is set by LaTeX in Nimbus Sans (package helvet), the font of that
figure; otherwise matplotlib's own PDF writer is used with the closest
installed sans-serif font.

Width: one column = 3.35 in.
"""
import os
import shutil
import sys

import matplotlib

TEX = shutil.which("pdflatex") is not None
matplotlib.use("pgf" if TEX else "Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import Patch

COL = 3.35
# colour pairs of the introductory figure: line colour, pale fill
BLUE, BLUE_F = "#2166AC", "#E2EEF9"
RED, RED_F = "#BE2823", "#FCE2DE"
GREY, GREY_F = "#6E6E6E", "#E2E2E2"
INK = "#000000"
FS, FS_S, FS_T = 6.5, 5.8, 7.0          # body, small, panel title
LW = 0.6

plt.rcParams.update({
    "font.size": FS, "axes.edgecolor": GREY, "axes.linewidth": LW, "axes.labelcolor": INK, "text.color": INK,
    "xtick.color": INK, "ytick.color": INK, "xtick.major.width": LW, "ytick.major.width": 0,
    "xtick.major.size": 2.5, "ytick.major.size": 0, "xtick.labelsize": FS, "ytick.labelsize": FS,
    "axes.labelsize": FS, "legend.frameon": False, "legend.fontsize": FS, "figure.dpi": 150,
})
if TEX:
    plt.rcParams.update({
        "pgf.texsystem": "pdflatex", "pgf.rcfonts": False, "font.family": "sans-serif",
        "pgf.preamble": r"\usepackage[T1]{fontenc}\usepackage{helvet}\renewcommand{\familydefault}{\sfdefault}",
    })
else:
    plt.rcParams.update({"pdf.fonttype": 42, "font.family": ["Nimbus Sans", "Helvetica", "Arial", "Liberation Sans", "DejaVu Sans"]})


def t(s):
    """Text for a label: escape the characters LaTeX treats specially when LaTeX sets the text."""
    return s.replace("%", r"\%").replace("&", r"\&") if TEX else s


# segment styles: (fill, edge and hatch colour, text colour, hatch pattern)
SOLID_BLUE, PALE_BLUE = (BLUE, BLUE, "white", None), (BLUE_F, BLUE, INK, "////")
SOLID_RED, PALE_RED = (RED, RED, "white", None), (RED_F, RED, INK, "xxxx")
PALE_GREY = ("white", GREY, INK, "\\\\\\\\")
plt.rcParams["hatch.linewidth"] = 0.35


def bar(ax, y, width, left, style, height=0.56):
    ax.barh(y, width, left=left, height=height, color=style[0], edgecolor=style[1], linewidth=LW, hatch=style[3])


def label(ax, x, y, s, style, **kw):
    """A value label on a segment; on patterned segments it sits on a small plain patch so it stays readable."""
    box = None if style[3] is None else dict(facecolor=style[0], edgecolor="none", pad=0.35)
    ax.text(x, y, s, ha="center", va="center", fontsize=FS_S, color=style[2], fontweight="bold", bbox=box, **kw)


def legend(ax, styles, labels, **kw):
    ax.legend(handles=[Patch(facecolor=s[0], edgecolor=s[1], linewidth=LW, hatch=s[3], label=t(l)) for s, l in zip(styles, labels)],
              handlelength=1.6, handleheight=0.9, **kw)


def clean(ax, keep=("bottom",)):
    for sp in ["top", "right", "left", "bottom"]:
        ax.spines[sp].set_visible(sp in keep)


def save(fig, out, name):
    fig.savefig(f"{out}/figures/{name}.pdf")
    fig.savefig(f"{out}/figures/{name}.png", dpi=300)
    plt.close(fig)


# ---------------------------------------------------------------------------
def stacked(ax, rows, styles, labels, counts=False):
    """Horizontal 100% bars. rows: (label, counts per segment). The third segment (dismissals) is labelled above."""
    for i, (lab, c) in enumerate(rows):
        n, left = sum(c), 0
        for j, v in enumerate(c):
            w = 100 * v / n
            bar(ax, i, w, left, styles[j])
            txt = f"{v} ({w:.0f}%)" if counts else f"{w:.0f}%"
            if counts and j == 2:
                ax.plot([left + w / 2] * 2, [i - 0.28, i - 0.40], color=GREY, lw=0.4, clip_on=False)
                ax.text(left + w / 2, i - 0.44, t(txt), ha="center", va="bottom", fontsize=FS_S)
            elif w >= 8.5:
                label(ax, left + w / 2, i, t(txt), styles[j])
            left += w
        ax.text(-2.5, i - 0.13, t(lab), ha="right", va="center", fontsize=FS)
        ax.text(-2.5, i + 0.17, f"n = {n}", ha="right", va="center", fontsize=FS_S, color=GREY)
    ax.set_ylim(len(rows) - 0.5, -0.62 if counts else -0.5)
    ax.set_xlim(0, 100)
    ax.set_yticks([])
    ax.set_xticks([0, 25, 50, 75, 100])
    clean(ax)
    legend(ax, styles, labels, ncol=2, loc="upper center", bbox_to_anchor=(0.36, -0.42 if counts else -0.27), columnspacing=1.4)


def fig_outcomes(out, r):
    """What happened to displayed suggestions, overall and by destination."""
    def counts(x):
        acc = x[x.outcome == "accepted"]
        return [int((acc.action_source == "apply_all").sum()), int((acc.action_source == "individual").sum()),
                int((x.outcome == "dismissed").sum()), int((~x.outcome.isin(["accepted", "dismissed"])).sum())]
    rows = [("All destinations", counts(r))] + [(lab, counts(r[r.site == s])) for lab, s in
                                                [("Social post", "social"), ("Chatbot prompt", "chatbot"), ("Search query", "search")]]
    fig, ax = plt.subplots(figsize=(COL, 2.0))
    stacked(ax, rows, [SOLID_BLUE, PALE_BLUE, SOLID_RED, PALE_GREY],
            ["Accepted with Apply All", "Accepted one by one", "Dismissed", "Left without a decision"])
    ax.axhline(0.5, color=GREY_F, lw=LW)
    ax.set_xlabel(t("Share of displayed suggestions (%)"))
    fig.subplots_adjust(left=0.27, right=0.96, top=0.98, bottom=0.38)
    save(fig, out, "fig4_suggestion_outcomes")


def fig_utility_outcomes(out, r):
    """Outcome of displayed suggestions by utility label (labels the annotators agree on)."""
    def counts(x):
        acc = x[x.outcome == "accepted"]
        return [int((acc.action_source == "individual").sum()), int((acc.action_source == "apply_all").sum()),
                int((x.outcome == "dismissed").sum()), int((~x.outcome.isin(["accepted", "dismissed"])).sum())]
    rows = [("Judged to preserve utility", counts(r[r.utility == "P"])),
            ("Judged to reduce or break utility", counts(r[r.utility.isin(["R", "B"])]))]
    fig, ax = plt.subplots(figsize=(COL, 1.7))
    stacked(ax, rows, [PALE_BLUE, SOLID_BLUE, SOLID_RED, PALE_GREY],
            ["Accepted individually", "Accepted in bulk", "Dismissed", "Left undecided"], counts=True)
    ax.set_xlabel(t("Displayed suggestions (%)"))
    fig.subplots_adjust(left=0.41, right=0.96, top=0.93, bottom=0.50)
    save(fig, out, "fig_utility_outcomes")


def both_kinds_counts(r, task=None):
    """Requests that displayed both kinds of replacement (agreed labels), by how they ended:
    all accepted with Apply All, all accepted individually, none accepted, some accepted."""
    if task is not None:
        r = r[r.task == task]
    g = r.groupby("attempt_id")
    q = pd.DataFrame({
        "n": g.size(), "acc": g.outcome.apply(lambda s: (s == "accepted").sum()),
        "bulk": g.action_source.apply(lambda s: (s == "apply_all").any()),
        "nP": g.utility.apply(lambda s: (s == "P").sum()), "nN": g.utility.apply(lambda s: s.isin(["R", "B"]).sum()),
    })
    q = q[(q.nP > 0) & (q.nN > 0)]
    full = q.acc == q.n
    return [int((full & q.bulk).sum()), int((full & ~q.bulk).sum()), int((q.acc == 0).sum()), int(((q.acc > 0) & ~full).sum())]


def fig_both_kinds(out, r):
    """How the requests that displayed both kinds of replacement ended, for all of them and for the health query."""
    rows = [("All requests displaying\nboth kinds", both_kinds_counts(r)),
            ("Health query only", both_kinds_counts(r, "chat_health"))]
    styles = [SOLID_BLUE, PALE_BLUE, PALE_GREY, PALE_RED]
    fig, ax = plt.subplots(figsize=(COL, 1.55))
    for i, (lab, c) in enumerate(rows):
        n, left = sum(c), 0
        for j, v in enumerate(c):
            w = 100 * v / n
            bar(ax, i, w, left, styles[j])
            if v:
                label(ax, left + w / 2, i, str(v), styles[j])
            left += w
        two = "\n" in lab
        ax.text(-2.5, i - (0.20 if two else 0.13), t(lab), ha="right", va="center", fontsize=FS, linespacing=1.05)
        ax.text(-2.5, i + (0.30 if two else 0.17), f"n = {n}", ha="right", va="center", fontsize=FS_S, color=GREY)
    ax.set_ylim(len(rows) - 0.5, -0.5)
    ax.set_xlim(0, 100)
    ax.set_yticks([])
    ax.set_xticks([0, 25, 50, 75, 100])
    clean(ax)
    legend(ax, styles, ["Accepted all with Apply All", "Accepted all individually", "Accepted none", "Accepted some, not all"],
           ncol=2, loc="upper center", bbox_to_anchor=(0.30, -0.50), columnspacing=1.4)
    ax.set_xlabel(t("Requests (%)"))
    fig.subplots_adjust(left=0.33, right=0.96, top=0.97, bottom=0.50)
    save(fig, out, "fig_both_kinds_requests")


def fig_stated_enacted(out, D):
    """Stated control preferences (a) above behaviour types from the logs (b)."""
    fig = plt.figure(figsize=(COL, 3.25))
    a1 = fig.add_axes([0.52, 0.575, 0.40, 0.355])
    a2 = fig.add_axes([0.52, 0.105, 0.40, 0.32])
    stated = [("Preferred role of the tool", None),
              ("Tool recommends, I decide", int((D.p_control == 5).sum())),
              ("I decide without recommendations", int((D.p_control == 4).sum())),
              ("Tool acts for me", int((D.p_control == 1).sum())),
              ("If the tool and I disagree", None),
              ("Follow my own judgement", int((D.p_conflict == 1).sum())),
              ("Depends on the situation", int((D.p_conflict == 2).sum())),
              ("Follow the tool", int((D.p_conflict == 3).sum()))]
    y, ticks = 0, []
    for lab, v in stated:
        if v is None:
            a1.text(-0.03, y, lab, transform=a1.get_yaxis_transform(), ha="right", va="center", fontsize=FS, style="italic")
        else:
            bar(a1, y, v, 0, PALE_BLUE)
            a1.text(v + 1.2, y, str(v), va="center", fontsize=FS_S)
            ticks.append((y, lab))
        y += 1 if v is not None else 0.85
    a1.set_yticks([p for p, _ in ticks], [l for _, l in ticks])
    a1.set_ylim(y - 0.4, -0.6)
    fig.text(0.02, 0.965, "(a) What participants said", fontsize=FS_T, fontweight="bold", va="center")

    order = ["Bulk accept only", "Accepted some, left the rest", "Requested, then left",
             "Selective (ever dismissed)", "Accepted all, one by one", "Never requested"]
    nice = {"Bulk accept only": "Accepted only with Apply All", "Accepted some, left the rest": "Accepted some, left the rest undecided",
            "Requested, then left": "Requested suggestions, decided none",
            "Selective (ever dismissed)": "Dismissed at least one suggestion",
            "Accepted all, one by one": "Accepted every suggestion one by one",
            "Never requested": "Never requested suggestions"}
    vc = D.behaviour_type.value_counts()
    for i, k in enumerate(order):
        v = int(vc.get(k, 0))
        bar(a2, i, v, 0, PALE_GREY if k == "Never requested" else PALE_BLUE)
        a2.text(v + 1.2, i, str(v), va="center", fontsize=FS_S)
    a2.set_yticks(range(len(order)), [nice[k] for k in order])
    a2.set_ylim(len(order) - 0.4, -0.6)
    fig.text(0.02, 0.465, "(b) What the logs show", fontsize=FS_T, fontweight="bold", va="center")
    for ax in (a1, a2):
        ax.set_xlim(0, 50)
        ax.set_xticks([0, 10, 20, 30, 40, 50])
        ax.set_xlabel("Participants (of 50)")
        clean(ax)
    save(fig, out, "fig5_stated_vs_enacted_control")


def fig_expect_comfort(out, D):
    """Expectations before the disclosure (top) and comfort after it (bottom)."""
    blocks = [
        ("Expected before the disclosure", ["Definitely not", "Probably not", "Not sure", "Probably yes", "Definitely yes"],
         [("e_read", "The tool can read text\nI type or paste"),
          ("e_local", "Most sensitive information\nis processed on my device"),
          ("e_ext", "Some information is sent\nto external servers")]),
        ("Comfort after the disclosure", ["Very uncomfortable", "Uncomfortable", "Neutral", "Comfortable", "Very comfortable"],
         [("cf_read", "The tool reads text\nI type or paste"),
          ("cf_backend", "Typed text is sent to the\nbackend for suggestions"),
          ("cf_meta", "Website details and data\ncategories are sent to the backend"),
          ("cf_overall", "The tool's data\npractices overall")]),
    ]
    styles = [SOLID_RED, PALE_RED, PALE_GREY, PALE_BLUE, SOLID_BLUE]   # as in the legend, left to right
    fig = plt.figure(figsize=(COL, 3.75))
    axes = [fig.add_axes([0.475, 0.625, 0.41, 0.23]), fig.add_axes([0.475, 0.125, 0.41, 0.30])]
    for ax, (title, levels, items), ty in zip(axes, blocks, [0.978, 0.545]):
        for i, (col, lab) in enumerate(items):
            v = D[col].dropna()
            p = np.array([(v == k).mean() * 100 for k in range(1, 6)])
            left = -(p[0] + p[1] + p[2] / 2)
            for j in range(5):
                bar(ax, i, p[j], left, styles[j], height=0.6)
                if p[j] >= 13:
                    label(ax, left + p[j] / 2, i, f"{p[j]:.0f}", styles[j])
                left += p[j]
            ax.text(106, i, t(f"{p[3] + p[4]:.0f}%"), va="center", ha="left", fontsize=FS, fontweight="bold")
        ax.set_yticks(range(len(items)), [l for _, l in items])
        ax.set_ylim(len(items) - 0.45, -0.55)
        ax.set_xlim(-100, 100)
        ax.axvline(0, color=GREY, lw=0.4, zorder=0)
        ax.set_xticks([-100, -50, 0, 50, 100], ["100", "50", "0", "50", "100"])
        clean(ax)
        fig.text(0.02, ty, title, fontsize=FS_T, fontweight="bold", va="center")
        legend(ax, styles, levels, ncol=3, loc="lower right", bbox_to_anchor=(1.27, 1.0), columnspacing=0.8,
               handletextpad=0.4, borderaxespad=0.1)
    fig.text(0.5, 0.025, t("Share of participants (%), centred on the middle category"), ha="center", va="center", fontsize=FS)
    save(fig, out, "fig6_expectations_and_comfort")


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(f"{out}/figures", exist_ok=True)
    D = pd.read_csv(f"{out}/private/participant_level.csv")
    r = pd.read_csv(f"{out}/private/suggestion_level.csv")
    fig_outcomes(out, r)
    fig_utility_outcomes(out, r)
    fig_both_kinds(out, r)
    fig_stated_enacted(out, D)
    fig_expect_comfort(out, D)
    print("figures written to", f"{out}/figures")
