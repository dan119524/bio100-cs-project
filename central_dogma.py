"""
Central Dogma Simulator — Bio100 CS Project
Animates the flow of genetic information:
  Step 1 — Transcription: DNA double helix unzips, mRNA is built
  Step 2 — Translation:   Ribosome reads mRNA, tRNA delivers amino acids, protein grows
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.animation import FuncAnimation
from matplotlib.patches import FancyArrowPatch

# ── DNA template sequence (kept short for clear animation) ──────────────────
DNA_TEMPLATE   = "TACGAAATGCCCGTA"   # 3'-5' template strand
DNA_CODING     = "ATGCTTTACGGGCAT"   # 5'-3' coding strand (complement)
MRNA_SEQUENCE  = "AUGCUUUACGGGCAU"   # mRNA (same as coding, U instead of T)

# Codon → amino acid (simplified)
CODON_TABLE = {
    "AUG": "Met", "CUU": "Leu", "UAC": "Tyr",
    "GGG": "Gly", "CAU": "His", "UAA": "Stop",
    "UAG": "Stop", "UGA": "Stop",
}

# Complementary base pairing colors
BASE_COLORS = {
    "A": "#e74c3c", "T": "#3498db",
    "U": "#3498db", "G": "#2ecc71",
    "C": "#f39c12",
}

AMINO_COLORS = ["#9b59b6", "#1abc9c", "#e67e22", "#e74c3c", "#3498db", "#f1c40f"]

# ── Layout constants ─────────────────────────────────────────────────────────
BASE_W = 0.55      # width per base
BASE_H = 0.4       # height of a base box
STRAND_GAP = 0.55  # vertical gap between DNA strands


def base_color(b):
    return BASE_COLORS.get(b.upper(), "#aaaaaa")


# ════════════════════════════════════════════════════════════════════════════
# STEP 1 — TRANSCRIPTION
# ════════════════════════════════════════════════════════════════════════════

def run_transcription(on_done):
    n = len(DNA_TEMPLATE)
    fig, ax = plt.subplots(figsize=(13, 5))
    fig.patch.set_facecolor("#1a1a2e")
    ax.set_facecolor("#1a1a2e")
    ax.set_xlim(-0.8, n * BASE_W + 0.8)
    ax.set_ylim(-2.5, 2.8)
    ax.axis("off")
    fig.suptitle("CENTRAL DOGMA  ▸  Step 1: Transcription  (DNA → mRNA)",
                 color="white", fontsize=13, y=0.98)

    # Labels
    ax.text(-0.6, 1.2,  "DNA coding  5'→3'", color="#aaaaff", fontsize=8, va="center")
    ax.text(-0.6, 0.0,  "Template    3'→5'", color="#ffaaaa", fontsize=8, va="center")
    ax.text(-0.6, -1.5, "mRNA        5'→3'", color="#aaffaa", fontsize=8, va="center")

    # Draw full DNA (both strands static)
    for i in range(n):
        x = i * BASE_W
        for strand_y, seq, label_y in [(1.2, DNA_CODING, 1.2), (0.0, DNA_TEMPLATE, 0.0)]:
            rect = mpatches.FancyBboxPatch(
                (x - BASE_W * 0.45, strand_y - BASE_H / 2),
                BASE_W * 0.9, BASE_H,
                boxstyle="round,pad=0.03",
                color=base_color(seq[i]), ec="white", lw=0.6, zorder=2)
            ax.add_patch(rect)
            ax.text(x, strand_y, seq[i], ha="center", va="center",
                    fontsize=9, color="white", fontweight="bold", zorder=3)
        # H-bond lines
        ax.plot([x, x], [BASE_H / 2, STRAND_GAP - BASE_H / 2],
                color="white", lw=0.8, ls="--", alpha=0.4, zorder=1)

    # RNA Pol marker
    rna_pol = ax.text(0, 2.3, "RNA Polymerase", ha="center",
                      color="#f0e68c", fontsize=9,
                      bbox=dict(boxstyle="round,pad=0.3", fc="#333355", ec="#f0e68c", lw=1))
    rna_pol_arrow = ax.annotate("", xy=(0, 1.6), xytext=(0, 2.1),
                                 arrowprops=dict(arrowstyle="->", color="#f0e68c", lw=1.5))

    progress_text = ax.text(n * BASE_W / 2, -2.3,
                             "Unwinding DNA and building mRNA...",
                             ha="center", color="#aaaaaa", fontsize=9)

    mrna_boxes = []
    frames_total = n + 20

    def update(frame):
        nonlocal rna_pol_arrow
        revealed = min(frame, n)

        # Move RNA pol marker
        pol_x = revealed * BASE_W
        rna_pol.set_position((max(pol_x, 0.3), 2.3))
        rna_pol_arrow.remove()
        rna_pol_arrow = ax.annotate("", xy=(pol_x, 1.6), xytext=(pol_x, 2.1),
                                     arrowprops=dict(arrowstyle="->",
                                                     color="#f0e68c", lw=1.5))

        # Add new mRNA base
        if frame < n:
            x = frame * BASE_W
            rect = mpatches.FancyBboxPatch(
                (x - BASE_W * 0.45, -1.5 - BASE_H / 2),
                BASE_W * 0.9, BASE_H,
                boxstyle="round,pad=0.03",
                color=base_color(MRNA_SEQUENCE[frame]),
                ec="#00ff99", lw=1, zorder=2)
            ax.add_patch(rect)
            ax.text(x, -1.5, MRNA_SEQUENCE[frame], ha="center", va="center",
                    fontsize=9, color="white", fontweight="bold", zorder=3)
            mrna_boxes.append(rect)

            # dashed bond from template to mRNA
            ax.plot([x, x], [-BASE_H / 2, -1.5 + BASE_H / 2],
                    color="#00ff99", lw=0.7, ls=":", alpha=0.5, zorder=1)

        if frame >= n:
            progress_text.set_text("Transcription complete! mRNA is ready.")
            progress_text.set_color("#aaffaa")

        return []

    ani = FuncAnimation(fig, update, frames=frames_total,
                        interval=120, repeat=False)

    def on_close(event):
        plt.close(fig)
        on_done()

    fig.canvas.mpl_connect("close_event", on_close)
    plt.tight_layout()
    plt.show()


# ════════════════════════════════════════════════════════════════════════════
# STEP 2 — TRANSLATION
# ════════════════════════════════════════════════════════════════════════════

def run_translation():
    codons = [MRNA_SEQUENCE[i:i+3] for i in range(0, len(MRNA_SEQUENCE) - 2, 3)]
    n_codons = len(codons)

    fig, ax = plt.subplots(figsize=(12, 6))
    fig.patch.set_facecolor("#1a1a2e")
    ax.set_facecolor("#1a1a2e")
    ax.set_xlim(-1.5, n_codons * 2.0 + 1.5)
    ax.set_ylim(-2.5, 3.5)
    ax.axis("off")
    fig.suptitle("CENTRAL DOGMA  ▸  Step 2: Translation  (mRNA → Protein)",
                 color="white", fontsize=13, y=0.98)

    CODON_W = 1.8
    MRNA_Y  = 0.0

    # Draw full mRNA strip
    ax.text(-1.2, MRNA_Y, "mRNA  5'→", color="#aaffaa", fontsize=9, va="center")
    for i, codon in enumerate(codons):
        cx = i * CODON_W
        rect = mpatches.FancyBboxPatch(
            (cx - 0.8, MRNA_Y - 0.3), 1.6, 0.6,
            boxstyle="round,pad=0.05",
            color="#1a5f3f", ec="#00ff99", lw=1.2, zorder=2)
        ax.add_patch(rect)
        ax.text(cx, MRNA_Y, codon, ha="center", va="center",
                fontsize=10, color="#aaffaa", fontweight="bold", zorder=3)

    # Ribosome box (drawn around current codon)
    ribo_patch = mpatches.FancyBboxPatch(
        (-0.9, MRNA_Y - 0.65), 1.8, 1.3,
        boxstyle="round,pad=0.08",
        color="none", ec="#f0e68c", lw=2.5, zorder=5)
    ax.add_patch(ribo_patch)
    ribo_label = ax.text(0, MRNA_Y + 0.85, "Ribosome",
                         ha="center", color="#f0e68c", fontsize=8, zorder=5)

    # tRNA arrow placeholder
    trna_arrow = [None]
    trna_label = [None]
    trna_aa_label = [None]

    # Protein chain
    protein_patches = []
    protein_labels  = []
    PROTEIN_Y = 2.6
    STOP_FLAG = [False]

    progress_text = ax.text(n_codons * CODON_W / 2, -2.1,
                             "Ribosome reading mRNA codon by codon...",
                             ha="center", color="#aaaaaa", fontsize=9)

    FRAMES_PER_CODON = 30
    total_frames = n_codons * FRAMES_PER_CODON + 20

    def update(frame):
        codon_idx = min(frame // FRAMES_PER_CODON, n_codons - 1)
        phase = (frame % FRAMES_PER_CODON) / FRAMES_PER_CODON  # 0→1

        if STOP_FLAG[0]:
            return []

        cx = codon_idx * CODON_W

        # Move ribosome
        ribo_patch.set_x(cx - 0.9)
        ribo_label.set_x(cx)

        # tRNA descending animation
        codon = codons[codon_idx]
        aa = CODON_TABLE.get(codon, "???")

        if trna_arrow[0]:
            trna_arrow[0].remove()
            trna_arrow[0] = None
        if trna_label[0]:
            trna_label[0].remove()
            trna_label[0] = None
        if trna_aa_label[0]:
            trna_aa_label[0].remove()
            trna_aa_label[0] = None

        if aa != "Stop":
            tRNA_start_y = 3.2
            tRNA_end_y   = MRNA_Y + 0.7
            tRNA_y = tRNA_start_y - phase * (tRNA_start_y - tRNA_end_y)

            trna_arrow[0] = ax.annotate(
                "", xy=(cx, tRNA_end_y), xytext=(cx, tRNA_y + 0.3),
                arrowprops=dict(arrowstyle="-|>", color="#ff9999",
                                lw=1.5, mutation_scale=12),
                zorder=4)
            trna_label[0] = ax.text(cx, tRNA_y + 0.5, f"tRNA\n({codon})",
                                     ha="center", va="bottom",
                                     color="#ff9999", fontsize=7, zorder=4)
            trna_aa_label[0] = ax.text(cx, tRNA_y + 0.15, aa,
                                        ha="center", va="bottom",
                                        color="white", fontsize=8,
                                        fontweight="bold", zorder=4)

        # Add amino acid to chain at end of codon window
        if phase > 0.85 and codon_idx == len(protein_patches):
            if aa == "Stop":
                STOP_FLAG[0] = True
                progress_text.set_text(
                    f"Stop codon '{codon}' reached — protein chain complete!")
                progress_text.set_color("#ffaaaa")
                # release ribosome visual
                ribo_patch.set_visible(False)
                ribo_label.set_visible(False)
                return []

            aa_x = len(protein_patches) * 1.55 + 0.2
            color = AMINO_COLORS[len(protein_patches) % len(AMINO_COLORS)]
            circle = plt.Circle((aa_x, PROTEIN_Y), 0.38,
                                 color=color, ec="white", lw=1, zorder=3)
            ax.add_patch(circle)
            aa_text = ax.text(aa_x, PROTEIN_Y, aa[:3],
                               ha="center", va="center",
                               fontsize=7, color="white",
                               fontweight="bold", zorder=4)
            if protein_patches:
                prev_x = (len(protein_patches) - 1) * 1.55 + 0.2
                ax.plot([prev_x + 0.38, aa_x - 0.38], [PROTEIN_Y, PROTEIN_Y],
                        color="#aaaaaa", lw=1.5, zorder=2)

            protein_patches.append(circle)
            protein_labels.append(aa_text)

            if len(protein_patches) == 1:
                ax.text(aa_x, PROTEIN_Y + 0.65, "Protein chain",
                        ha="center", color="#aaaaff", fontsize=8)

        return []

    ani = FuncAnimation(fig, update, frames=total_frames,
                        interval=50, repeat=False)
    plt.tight_layout()
    plt.show()


# ════════════════════════════════════════════════════════════════════════════
# ENTRY POINT
# ════════════════════════════════════════════════════════════════════════════

def run():
    print("\n--- Central Dogma Simulator ---")
    print("  [1] Transcription  (DNA → mRNA)")
    print("  [2] Translation    (mRNA → Protein)")
    choice = input("\nChoose step: ").strip()
    if choice == "1":
        run_transcription(on_done=lambda: None)
    elif choice == "2":
        run_translation()
    else:
        print("Invalid choice. Enter 1 or 2.")


if __name__ == "__main__":
    run()
