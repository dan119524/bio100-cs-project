"""
Paper Diagram — Meiosis vs Mitosis
Draws all 7 scenes on one sheet like a hand-drawn study guide.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import numpy as np

# ── Palette (slightly muted — "pencil on paper" feel) ────────────────────────
PAPER  = "#fdf6e3"
INK    = "#2c2c2c"
MAT    = "#c0392b"
PAT    = "#2980b9"
REC    = "#8e44ad"
GREEN  = "#27ae60"
GOLD   = "#e67e22"
LGRAY  = "#aaaaaa"

def run():
    fig, axes = plt.subplots(2, 4, figsize=(18, 10))
    fig.patch.set_facecolor(PAPER)

    # Flatten and hide the 8th slot (we only have 7 scenes)
    axs = axes.flatten()
    axs[7].axis("off")
    axs[7].set_facecolor(PAPER)

    titles = [
        "① Overview",
        "② Prophase I",
        "③ Metaphase I",
        "④ Anaphase I",
        "⑤ Telophase I",
        "⑥ Meiosis II",
        "⑦ Final Result",
    ]

    for ax in axs[:7]:
        ax.set_facecolor(PAPER)
        ax.set_aspect("equal")
        ax.axis("off")
        for spine in ax.spines.values():
            spine.set_visible(False)

    def box(ax, cx, cy, w, h, ec=INK, fc=PAPER, lw=1.5, zorder=1, radius=0.05):
        r = FancyBboxPatch((cx - w/2, cy - h/2), w, h,
                           boxstyle=f"round,pad={radius}",
                           fc=fc, ec=ec, lw=lw, zorder=zorder)
        ax.add_patch(r)
        return r

    def circle(ax, cx, cy, r, fc=PAPER, ec=INK, lw=1.8, zorder=1):
        c = plt.Circle((cx, cy), r, fc=fc, ec=ec, lw=lw, zorder=zorder)
        ax.add_patch(c)

    def chrom(ax, cx, cy, length, color, lw=5):
        ax.plot([cx, cx], [cy - length/2, cy + length/2],
                color=color, lw=lw, solid_capstyle="round", zorder=3)

    def dot(ax, cx, cy, color, r=0.04):
        c = plt.Circle((cx, cy), r, fc="white", ec=color, lw=1.5, zorder=4)
        ax.add_patch(c)

    def label(ax, x, y, txt, color=INK, size=7.5, bold=False,
              ha="center", va="center"):
        ax.text(x, y, txt, ha=ha, va=va, color=color, fontsize=size,
                fontweight="bold" if bold else "normal",
                fontfamily="DejaVu Sans")

    def arrow(ax, x1, y1, x2, y2, color=INK, lw=1.2):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", color=color,
                                   lw=lw, mutation_scale=10))

    def section_title(ax, title):
        ax.text(0.5, 0.97, title, transform=ax.transAxes,
                ha="center", va="top", fontsize=9.5, color=INK,
                fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.25", fc=GOLD,
                          ec="none", alpha=0.35))

    # ════════════════════════════════════════════════════════════════════════
    # SCENE 0 — Overview
    # ════════════════════════════════════════════════════════════════════════
    ax = axs[0]
    ax.set_xlim(-5, 5)
    ax.set_ylim(-4, 4)
    section_title(ax, titles[0])

    # Divider
    ax.plot([0, 0], [-3.8, 3.5], color=LGRAY, lw=1, ls="--", alpha=0.6)
    label(ax, 0, 3.3, "VS", INK, 9, bold=True)

    # MITOSIS side
    label(ax, -2.8, 3.3, "MITOSIS", GREEN, 9, bold=True)
    circle(ax, -2.8, 1.4, 1.0, ec=GREEN)
    chrom(ax, -3.1, 1.4, 0.7, MAT)
    chrom(ax, -2.5, 1.4, 0.7, PAT)
    arrow(ax, -3.3, 0.6, -3.7, -0.3)
    arrow(ax, -2.3, 0.6, -1.9, -0.3)
    circle(ax, -3.8, -0.9, 0.65, ec=GREEN, fc="#e8f8ee")
    circle(ax, -1.8, -0.9, 0.65, ec=GREEN, fc="#e8f8ee")
    chrom(ax, -4.0, -0.9, 0.45, MAT)
    chrom(ax, -3.6, -0.9, 0.45, PAT)
    chrom(ax, -2.0, -0.9, 0.45, MAT)
    chrom(ax, -1.6, -0.9, 0.45, PAT)
    label(ax, -3.8, -0.9, "2n", GREEN, 7, bold=True)
    label(ax, -1.8, -0.9, "2n", GREEN, 7, bold=True)
    label(ax, -2.8, -2.1, "2 identical\ndiploid cells", GREEN, 7)

    # MEIOSIS side
    label(ax, 2.8, 3.3, "MEIOSIS", MAT, 9, bold=True)
    circle(ax, 2.8, 1.4, 1.0, ec=MAT)
    chrom(ax, 2.5, 1.4, 0.7, MAT)
    chrom(ax, 3.1, 1.4, 0.7, PAT)
    arrow(ax, 2.8, 0.4, 2.8, -0.2)
    for dx in [-1.3, -0.43, 0.43, 1.3]:
        circle(ax, 2.8 + dx, -0.9, 0.38, ec=MAT, fc="#fce8e8")
        label(ax, 2.8 + dx, -0.9, "n", MAT, 7, bold=True)
    label(ax, 2.8, -2.1, "4 unique\nhaploid cells", MAT, 7)

    # ════════════════════════════════════════════════════════════════════════
    # SCENE 1 — Prophase I
    # ════════════════════════════════════════════════════════════════════════
    ax = axs[1]
    ax.set_xlim(-4, 4)
    ax.set_ylim(-4, 4)
    section_title(ax, titles[1])

    circle(ax, 0, 0, 3.2)

    # Pair 1 — synapsed, crossing over
    cx1 = -1.3
    chrom(ax, cx1 - 0.26, 0.3, 1.0, MAT, lw=6)
    chrom(ax, cx1 + 0.26, 0.3, 1.0, PAT, lw=6)
    dot(ax, cx1 - 0.26, 0.3, MAT)
    dot(ax, cx1 + 0.26, 0.3, PAT)
    # Chiasma X
    ax.plot([cx1 - 0.26, cx1 + 0.26], [0.55, 0.05],
            color=REC, lw=2.2, zorder=4)
    ax.plot([cx1 + 0.26, cx1 - 0.26], [0.55, 0.05],
            color=REC, lw=2.2, zorder=4)
    label(ax, cx1, 1.05, "Chiasma", REC, 7)
    # Recombinant top halves
    chrom(ax, cx1 - 0.26, 0.55 + 0.22, 0.44, REC, lw=6)
    chrom(ax, cx1 + 0.26, 0.55 + 0.22, 0.44, REC, lw=6)
    label(ax, cx1, -0.85, "Recombinant ↑", REC, 6.5)

    # Pair 2 — just synapsed
    cx2 = 1.3
    chrom(ax, cx2 - 0.24, -0.2, 0.75, MAT, lw=6)
    chrom(ax, cx2 + 0.24, -0.2, 0.75, PAT, lw=6)
    dot(ax, cx2 - 0.24, -0.2, MAT)
    dot(ax, cx2 + 0.24, -0.2, PAT)
    label(ax, cx2, -1.1, "Synapsis", INK, 6.5)

    label(ax, -1.3, 2.7, "Pair 1", LGRAY, 7)
    label(ax,  1.3, 2.7, "Pair 2", LGRAY, 7)

    # ════════════════════════════════════════════════════════════════════════
    # SCENE 2 — Metaphase I
    # ════════════════════════════════════════════════════════════════════════
    ax = axs[2]
    ax.set_xlim(-4, 4)
    ax.set_ylim(-4, 4)
    section_title(ax, titles[2])

    circle(ax, 0, 0, 3.2)
    ax.plot([-3.0, 3.0], [0, 0], color=GOLD, lw=1.6, ls="--", alpha=0.7, zorder=2)
    label(ax, 3.5, 0, "Plate", GOLD, 7)

    # Pair 1
    chrom(ax, -0.9,  0.65, 0.75, MAT, lw=6)
    chrom(ax, -0.9, -0.65, 0.75, REC, lw=6)
    dot(ax, -0.9,  0.65, MAT)
    dot(ax, -0.9, -0.65, REC)
    # Pair 2
    chrom(ax,  0.9,  0.65, 0.65, PAT, lw=6)
    chrom(ax,  0.9, -0.65, 0.65, MAT, lw=6)
    dot(ax,  0.9,  0.65, PAT)
    dot(ax,  0.9, -0.65, MAT)

    # Spindle fibers
    for cx in [-0.9, 0.9]:
        ax.plot([cx, 0],  [0.3, 2.8], color=INK, lw=0.6, alpha=0.2)
        ax.plot([cx, 0], [-0.3, -2.8], color=INK, lw=0.6, alpha=0.2)

    label(ax,  0,  2.9, "Pole 1", LGRAY, 7)
    label(ax,  0, -2.9, "Pole 2", LGRAY, 7)
    label(ax, -3.5, 0, "Random\norientation\n= Assortment", GOLD, 6.5)

    # ════════════════════════════════════════════════════════════════════════
    # SCENE 3 — Anaphase I
    # ════════════════════════════════════════════════════════════════════════
    ax = axs[3]
    ax.set_xlim(-4, 4)
    ax.set_ylim(-4, 4)
    section_title(ax, titles[3])

    circle(ax, 0, 0, 3.2)

    # Top pole
    chrom(ax, -0.9, 1.7, 0.7, MAT, lw=6)
    chrom(ax,  0.9, 1.7, 0.65, PAT, lw=6)
    dot(ax, -0.9, 1.7, MAT)
    dot(ax,  0.9, 1.7, PAT)
    arrow(ax, 0, 0.4, 0, 1.1, LGRAY)

    # Bottom pole
    chrom(ax, -0.9, -1.7, 0.7, REC, lw=6)
    chrom(ax,  0.9, -1.7, 0.65, MAT, lw=6)
    dot(ax, -0.9, -1.7, REC)
    dot(ax,  0.9, -1.7, MAT)
    arrow(ax, 0, -0.4, 0, -1.1, LGRAY)

    label(ax, 0,  2.9, "⬆ Pole 1", LGRAY, 7)
    label(ax, 0, -2.9, "⬇ Pole 2", LGRAY, 7)

    # Key note box
    box(ax, -0.1, 0, 3.2, 0.55, ec=MAT, fc="#fce8e8", lw=1.2)
    label(ax, -0.1, 0, "Sister chromatids stay joined!", MAT, 7, bold=True)

    # ════════════════════════════════════════════════════════════════════════
    # SCENE 4 — Telophase I
    # ════════════════════════════════════════════════════════════════════════
    ax = axs[4]
    ax.set_xlim(-4, 4)
    ax.set_ylim(-4, 4)
    section_title(ax, titles[4])

    # Top cell
    circle(ax, 0, 1.7, 1.3, ec="#00b4d8", fc="#e8f6fb")
    chrom(ax, -0.3, 1.7, 0.65, MAT, lw=5)
    chrom(ax,  0.3, 1.7, 0.55, PAT, lw=5)
    dot(ax, -0.3, 1.7, MAT)
    dot(ax,  0.3, 1.7, PAT)
    label(ax, 1.7, 1.7, "n", "#00b4d8", 9, bold=True)

    # Bottom cell
    circle(ax, 0, -1.7, 1.3, ec="#00b4d8", fc="#e8f6fb")
    chrom(ax, -0.3, -1.7, 0.65, REC, lw=5)
    chrom(ax,  0.3, -1.7, 0.55, MAT, lw=5)
    dot(ax, -0.3, -1.7, REC)
    dot(ax,  0.3, -1.7, MAT)
    label(ax, 1.7, -1.7, "n", "#00b4d8", 9, bold=True)

    # Cleavage furrow (gone — cells separated)
    label(ax, 0, 0, "Cytoplasm divides", LGRAY, 7)
    ax.annotate("", xy=(-0.5, 0.35), xytext=(-2.5, 0.35),
                arrowprops=dict(arrowstyle="->", color=LGRAY, lw=0.8))
    ax.annotate("", xy=(0.5, -0.35), xytext=(2.5, -0.35),
                arrowprops=dict(arrowstyle="->", color=LGRAY, lw=0.8))

    label(ax, 0, -3.5, "2 haploid cells (n), each with\nduplicated chromosomes", INK, 7)

    # ════════════════════════════════════════════════════════════════════════
    # SCENE 5 — Meiosis II
    # ════════════════════════════════════════════════════════════════════════
    ax = axs[5]
    ax.set_xlim(-5, 5)
    ax.set_ylim(-4, 4)
    section_title(ax, titles[5])

    for cx, c1, c2 in [(-2.8, MAT, PAT), (2.8, REC, MAT)]:
        circle(ax, cx, 0, 1.6, ec="#00b4d8", fc="#e8f6fb")
        # Metaphase II plate
        ax.plot([cx - 1.4, cx + 1.4], [0, 0],
                color=GOLD, lw=1.2, ls="--", alpha=0.6)
        # Chromatids separating
        chrom(ax, cx - 0.28,  0.65, 0.6, c1, lw=5)
        chrom(ax, cx + 0.28,  0.65, 0.5, c2, lw=5)
        chrom(ax, cx - 0.28, -0.65, 0.6, c1, lw=5)
        chrom(ax, cx + 0.28, -0.65, 0.5, c2, lw=5)
        dot(ax, cx - 0.28,  0.65, c1)
        dot(ax, cx + 0.28,  0.65, c2)
        dot(ax, cx - 0.28, -0.65, c1)
        dot(ax, cx + 0.28, -0.65, c2)
        # Division arrows
        arrow(ax, cx, 0.1, cx, 1.3, LGRAY, 0.9)
        arrow(ax, cx, -0.1, cx, -1.3, LGRAY, 0.9)

    label(ax, -2.8, -2.6, "Cell 1 dividing", LGRAY, 7)
    label(ax,  2.8, -2.6, "Cell 2 dividing", LGRAY, 7)
    label(ax, 0, -3.5, "Sister chromatids finally separate", INK, 7)

    # ════════════════════════════════════════════════════════════════════════
    # SCENE 6 — Final Result
    # ════════════════════════════════════════════════════════════════════════
    ax = axs[6]
    ax.set_xlim(-5.5, 5.5)
    ax.set_ylim(-4.5, 4.5)
    section_title(ax, titles[6])

    gametes = [
        (-4.0, MAT,  PAT,  "Gamete 1"),
        (-1.3, MAT,  REC,  "Gamete 2"),
        ( 1.3, REC,  PAT,  "Gamete 3"),
        ( 4.0, REC,  REC,  "Gamete 4"),
    ]
    for cx, c1, c2, lbl in gametes:
        circle(ax, cx, 1.5, 0.9, ec="#00b4d8", fc="#e8f6fb")
        chrom(ax, cx - 0.22, 1.5, 0.65, c1, lw=5)
        chrom(ax, cx + 0.22, 1.5, 0.55, c2, lw=5)
        dot(ax, cx - 0.22, 1.5, c1)
        dot(ax, cx + 0.22, 1.5, c2)
        label(ax, cx, 1.5, "n", INK, 8, bold=True)
        label(ax, cx, 0.3, lbl, LGRAY, 7)

    # Summary table
    box(ax, 0, -1.5, 9.8, 1.5, ec=GOLD, fc="#fffbe6", lw=1.5, radius=0.1)
    label(ax, 0, -1.0, "Mitosis   →   2 identical diploid cells  (2n)", GREEN, 8)
    label(ax, 0, -1.65, "Meiosis  →   4 unique haploid cells  (n)", MAT,   8)
    label(ax, 0, -2.3, "Crossing over + Independent assortment = Genetic diversity", REC, 7.5, bold=True)

    # Bottom note
    label(ax, 0, -3.5,
          "DNA stays the same → Mitosis copies it exactly\n"
          "Meiosis shuffles it → that's why no two people are identical",
          INK, 7.5)

    # ── Global title & legend ─────────────────────────────────────────────────
    fig.suptitle("Meiosis vs. Mitosis — Study Sheet", fontsize=16,
                 color=INK, fontweight="bold", y=0.99)

    # Legend strip between the two rows
    legend_ax = fig.add_axes([0.01, 0.48, 0.98, 0.03])
    legend_ax.set_facecolor(PAPER)
    legend_ax.axis("off")
    for i, (color, name) in enumerate([(MAT, "Maternal"), (PAT, "Paternal"),
                                        (REC, "Recombinant"), (GREEN, "Mitosis"),
                                        ("#00b4d8", "Haploid cell")]):
        lx = 0.08 + i * 0.2
        legend_ax.plot([lx - 0.02, lx + 0.02], [0.5, 0.5],
                       color=color, lw=5, solid_capstyle="round",
                       transform=legend_ax.transAxes)
        legend_ax.text(lx + 0.025, 0.5, name, color=INK, fontsize=8,
                       va="center", transform=legend_ax.transAxes)

    plt.tight_layout(rect=[0, 0, 1, 0.98])
    plt.savefig("/Users/danieltewlde/bio100_cs_project/meiosis_study_sheet.png",
                dpi=150, bbox_inches="tight", facecolor=PAPER)
    plt.show()
    print("\nSaved: bio100_cs_project/meiosis_study_sheet.png")


if __name__ == "__main__":
    run()
