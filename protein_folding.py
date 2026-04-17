"""
Protein Folding Visualizer — Bio100 CS Project
Displays a 2D representation of an amino acid chain using a self-avoiding walk.
Hydrophobic residues are red, hydrophilic are blue.
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# Standard 1-letter amino acid codes and their properties
# H = hydrophobic, P = hydrophilic (polar)
AA_PROPERTIES = {
    "A": "H", "V": "H", "I": "H", "L": "H", "M": "H",
    "F": "H", "W": "H", "P": "H",
    "G": "P", "S": "P", "T": "P", "C": "P", "Y": "P",
    "H": "P", "D": "P", "E": "P", "N": "P", "Q": "P",
    "K": "P", "R": "P",
}

AA_FULL_NAMES = {
    "A": "Alanine",    "V": "Valine",      "I": "Isoleucine", "L": "Leucine",
    "M": "Methionine", "F": "Phenylalanine","W": "Tryptophan", "P": "Proline",
    "G": "Glycine",    "S": "Serine",       "T": "Threonine",  "C": "Cysteine",
    "Y": "Tyrosine",   "H": "Histidine",    "D": "Aspartate",  "E": "Glutamate",
    "N": "Asparagine", "Q": "Glutamine",    "K": "Lysine",     "R": "Arginine",
}

COLOR_H = "#e74c3c"   # red — hydrophobic
COLOR_P = "#3498db"   # blue — hydrophilic


def self_avoiding_walk(length, seed=42):
    """Generate 2D coordinates for the chain using a greedy self-avoiding walk."""
    rng = np.random.default_rng(seed)
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    pos = [(0, 0)]
    visited = {(0, 0)}

    for _ in range(length - 1):
        x, y = pos[-1]
        neighbors = [(x + dx, y + dy) for dx, dy in directions
                     if (x + dx, y + dy) not in visited]
        if not neighbors:
            # Dead end — backtrack heuristic: pick any direction anyway
            neighbors = [(x + dx, y + dy) for dx, dy in directions]
        next_pos = neighbors[rng.integers(len(neighbors))]
        pos.append(next_pos)
        visited.add(next_pos)

    return pos


def run(sequence="ACDEFGHIKLMNPQRSTVWY"):
    sequence = sequence.upper()
    # Filter to known amino acids
    sequence = "".join(aa for aa in sequence if aa in AA_PROPERTIES)
    if not sequence:
        print("No valid amino acid letters found.")
        return

    coords = self_avoiding_walk(len(sequence))
    xs = [c[0] for c in coords]
    ys = [c[1] for c in coords]

    fig, ax = plt.subplots(figsize=(10, 8))
    fig.patch.set_facecolor("#1a1a2e")
    ax.set_facecolor("#1a1a2e")
    ax.set_aspect("equal")
    ax.axis("off")
    fig.suptitle("Protein Folding Visualizer", color="white", fontsize=14, y=0.98)

    # Draw bonds (backbone)
    for i in range(len(xs) - 1):
        ax.plot([xs[i], xs[i + 1]], [ys[i], ys[i + 1]],
                color="#aaaaaa", lw=2, zorder=1)

    # Draw residues
    for i, aa in enumerate(sequence):
        prop = AA_PROPERTIES[aa]
        color = COLOR_H if prop == "H" else COLOR_P
        circle = plt.Circle((xs[i], ys[i]), 0.32, color=color,
                             ec="white", lw=1, zorder=2)
        ax.add_patch(circle)
        ax.text(xs[i], ys[i], aa, ha="center", va="center",
                fontsize=8, color="white", fontweight="bold", zorder=3)

    # Mark N- and C-terminus
    ax.text(xs[0], ys[0] + 0.5, "N-term", ha="center",
            color="#f0e68c", fontsize=8)
    ax.text(xs[-1], ys[-1] + 0.5, "C-term", ha="center",
            color="#f0e68c", fontsize=8)

    # Legend
    legend_h = mpatches.Patch(color=COLOR_H, label="Hydrophobic (nonpolar)")
    legend_p = mpatches.Patch(color=COLOR_P, label="Hydrophilic (polar)")
    ax.legend(handles=[legend_h, legend_p], loc="lower left",
              facecolor="#16213e", edgecolor="white",
              labelcolor="white", fontsize=9)

    # Info box
    h_count = sum(1 for aa in sequence if AA_PROPERTIES[aa] == "H")
    p_count = len(sequence) - h_count
    info = (f"Sequence length: {len(sequence)}  |  "
            f"Hydrophobic: {h_count}  |  Hydrophilic: {p_count}")
    ax.set_title(info, color="#aaaaaa", fontsize=9, pad=4)

    # Adjust view
    margin = 1.5
    ax.set_xlim(min(xs) - margin, max(xs) + margin)
    ax.set_ylim(min(ys) - margin, max(ys) + margin)

    plt.tight_layout()
    plt.show()


def run_interactive():
    print("\n--- Protein Folding Visualizer ---")
    print("Enter a protein sequence using 1-letter amino acid codes.")
    print("Valid letters: A C D E F G H I K L M N P Q R S T V W Y")
    print("(Press Enter to use a default example sequence)")
    seq = input("Sequence: ").strip()
    if not seq:
        seq = "MKTAYIAKQRQISFVKSHFSRQLEERLGLIEVQAPILSRVGDGTQDNLSGAEKAVQVKVKALPDAQFEVVHSLAKWKRQTLGQHDFSAGEGLYTHMKALRPDEDRLSPLHSVYVDQWDWERVMGDGERQFSTLKSTVEAIWAGIKATEAAVSEEFGLAPFLPDQIHFVHSQELLSRYPDLDAKGRERAIAKDLGAVFLVGIGGKLSDGHRHDVRAPDYDDWSTPSELGHAGLNGDILVWNPVLEDAFELSSMGIRVDADTLKHQLALTGEDEDTLSLQNKSTLQFIYESRQPIQFGISMLREAFNAAIPYAFAEGSTFNQIQYRPSPWLFLVDLHLAEHSYLQFDLIPPRPDRPHSFKQMFAPISLEKKAAFQDRQF"
    run(seq)


if __name__ == "__main__":
    run_interactive()
