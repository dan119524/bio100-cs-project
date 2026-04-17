"""
Cell Division Simulator — Bio100 CS Project
Animates the stages of mitosis using matplotlib.
Stages: Interphase → Prophase → Metaphase → Anaphase → Telophase → Cytokinesis
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation

STAGES = [
    "Interphase",
    "Prophase",
    "Metaphase",
    "Anaphase",
    "Telophase",
    "Cytokinesis",
]

STAGE_DESCRIPTIONS = [
    "DNA replicates inside the nucleus. Cell grows and prepares to divide.",
    "Chromosomes condense and become visible. Spindle fibers begin to form.",
    "Chromosomes line up at the cell's equator (metaphase plate).",
    "Sister chromatids are pulled apart toward opposite poles.",
    "Two new nuclei form. Chromosomes begin to uncoil.",
    "Cytoplasm divides. Two identical daughter cells are produced.",
]

FRAMES_PER_STAGE = 40
TOTAL_FRAMES = len(STAGES) * FRAMES_PER_STAGE

CHROMOSOME_PAIRS = [
    {"color": "#e74c3c", "offset": 0.15},
    {"color": "#3498db", "offset": 0.05},
    {"color": "#2ecc71", "offset": -0.05},
    {"color": "#f39c12", "offset": -0.15},
]


def run():
    fig, ax = plt.subplots(figsize=(8, 7))
    fig.patch.set_facecolor("#1a1a2e")
    ax.set_facecolor("#1a1a2e")
    ax.set_xlim(-1.5, 1.5)
    ax.set_ylim(-1.8, 1.8)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.suptitle("Cell Division — Mitosis", color="white", fontsize=14, y=0.97)

    stage_label = ax.text(0, 1.6, "", ha="center", va="center",
                          fontsize=13, color="#f0e68c", fontweight="bold")
    desc_label = ax.text(0, -1.55, "", ha="center", va="center",
                         fontsize=7.5, color="#aaaaaa", wrap=True,
                         multialignment="center")

    def draw_frame(frame):
        for patch in list(ax.patches):
            patch.remove()
        for line in list(ax.lines):
            line.remove()
        for txt in list(ax.texts)[2:]:
            txt.remove()

        stage_idx = frame // FRAMES_PER_STAGE
        t = (frame % FRAMES_PER_STAGE) / FRAMES_PER_STAGE  # 0→1 within stage

        stage_label.set_text(f"Stage {stage_idx + 1}/6: {STAGES[stage_idx]}")
        desc_label.set_text(STAGE_DESCRIPTIONS[stage_idx])

        if stage_idx == 5:  # Cytokinesis — two cells
            for sign, cx in [(-1, -0.65), (1, 0.65)]:
                cell = plt.Circle((cx, 0), 0.55, color="#16213e",
                                  ec="#00b4d8", lw=2, zorder=1)
                ax.add_patch(cell)
                # small nuclei
                nuc = plt.Circle((cx, 0), 0.18, color="#0f3460",
                                 ec="#e94560", lw=1.5, zorder=2)
                ax.add_patch(nuc)
                for ch in CHROMOSOME_PAIRS:
                    y = ch["offset"]
                    ax.plot([cx - 0.08, cx + 0.08], [y, y],
                            color=ch["color"], lw=3, solid_capstyle="round", zorder=3)
            # dividing line fades out
            alpha = max(0, 1 - t * 2)
            ax.axvline(0, color="white", lw=1, alpha=alpha, zorder=4)
        else:
            # Main cell outline
            cell_radius = 0.9 if stage_idx < 4 else 0.9 + t * 0.05
            cell = plt.Circle((0, 0), cell_radius, color="#16213e",
                               ec="#00b4d8", lw=2.5, zorder=1)
            ax.add_patch(cell)

            if stage_idx == 0:  # Interphase — visible nucleus
                nuc = plt.Circle((0, 0), 0.35, color="#0f3460",
                                 ec="#e94560", lw=2, zorder=2)
                ax.add_patch(nuc)
                # DNA squiggles inside nucleus
                for i, ch in enumerate(CHROMOSOME_PAIRS):
                    angle = i * (np.pi / 2) + 0.3
                    rx, ry = 0.18 * np.cos(angle), 0.18 * np.sin(angle)
                    ax.plot([rx - 0.06, rx + 0.06], [ry, ry],
                            color=ch["color"], lw=2, alpha=0.6, zorder=3)

            elif stage_idx == 1:  # Prophase — chromosomes condense, nucleus fades
                alpha_nuc = max(0, 1 - t)
                nuc = plt.Circle((0, 0), 0.35, color="#0f3460",
                                 ec="#e94560", lw=2, alpha=alpha_nuc, zorder=2)
                ax.add_patch(nuc)
                spread = 0.1 + t * 0.3
                for ch in CHROMOSOME_PAIRS:
                    y = ch["offset"] * (1 + t)
                    ax.plot([-0.12, 0.12], [y, y],
                            color=ch["color"], lw=4, solid_capstyle="round", zorder=3)

            elif stage_idx == 2:  # Metaphase — lined up at equator
                ax.axvline(0, color="white", lw=1, ls="--", alpha=0.4, zorder=2)
                for ch in CHROMOSOME_PAIRS:
                    y = ch["offset"]
                    # sister chromatids side by side
                    ax.plot([-0.12, 0.0], [y, y],
                            color=ch["color"], lw=4, solid_capstyle="round", zorder=3)
                    ax.plot([0.0, 0.12], [y, y],
                            color=ch["color"], lw=4, solid_capstyle="round",
                            alpha=0.55, zorder=3)
                    # spindle fibers
                    for pole_x in [-0.85, 0.85]:
                        ax.plot([0, pole_x], [y, 0],
                                color="white", lw=0.7, alpha=0.3, zorder=2)

            elif stage_idx == 3:  # Anaphase — chromatids pulled apart
                separation = t * 0.6
                for ch in CHROMOSOME_PAIRS:
                    y = ch["offset"]
                    ax.plot([-0.12 - separation, 0.0 - separation], [y, y],
                            color=ch["color"], lw=4, solid_capstyle="round", zorder=3)
                    ax.plot([0.0 + separation, 0.12 + separation], [y, y],
                            color=ch["color"], lw=4, solid_capstyle="round",
                            alpha=0.85, zorder=3)

            elif stage_idx == 4:  # Telophase — two forming nuclei
                for sign, nx in [(-1, -0.45), (1, 0.45)]:
                    nuc_r = 0.1 + t * 0.2
                    nuc = plt.Circle((nx, 0), nuc_r, color="#0f3460",
                                     ec="#e94560", lw=1.5, alpha=t, zorder=2)
                    ax.add_patch(nuc)
                    for ch in CHROMOSOME_PAIRS:
                        y = ch["offset"]
                        ax.plot([nx - 0.08, nx + 0.08], [y, y],
                                color=ch["color"], lw=3, solid_capstyle="round", zorder=3)
                # cleavage furrow appearing
                furrow_alpha = t * 0.8
                ax.axvline(0, color="white", lw=2, alpha=furrow_alpha, zorder=4)

    ani = FuncAnimation(fig, draw_frame, frames=TOTAL_FRAMES,
                        interval=60, repeat=True)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    run()
