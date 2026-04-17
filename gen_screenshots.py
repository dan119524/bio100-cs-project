"""Generate static screenshots from each simulator for the poster."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import os

OUT = "/Users/danieltewlde/bio100_cs_project/screenshots"
os.makedirs(OUT, exist_ok=True)

BG  = "#0d0d1a"
MAT = "#e05252"
PAT = "#4a9eda"
REC = "#a259d4"
CEL = "#00c4e8"
GOLD = "#f5e642"
GRAY = "#999999"
GREEN = "#3ddc84"
WHITE = "#f0f0f0"


def save(fig, name):
    fig.savefig(f"{OUT}/{name}.png", dpi=180, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"  Saved {name}.png")


# ── 1. Cell Division (Metaphase) ─────────────────────────────────────────
fig, ax = plt.subplots(figsize=(5, 4))
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)
ax.set_xlim(-1.5, 1.5); ax.set_ylim(-1.5, 1.5)
ax.set_aspect("equal"); ax.axis("off")
ax.set_title("Cell Division — Metaphase", color=WHITE, fontsize=11, pad=10)
cell = plt.Circle((0, 0), 1.1, fc="#16213e", ec=CEL, lw=2.5)
ax.add_patch(cell)
ax.axvline(0, color=WHITE, lw=1, ls="--", alpha=0.4)
chroms = [("#e74c3c", 0.2), ("#3498db", 0.07), ("#2ecc71", -0.07), ("#f39c12", -0.2)]
for col, y in chroms:
    ax.plot([-0.15, 0.15], [y, y], color=col, lw=5, solid_capstyle="round", zorder=3)
    for px in [-0.9, 0.9]:
        ax.plot([0, px], [y, 0], color=WHITE, lw=0.6, alpha=0.25)
save(fig, "cell_division")


# ── 2. Meiosis vs Mitosis (Overview) ─────────────────────────────────────
fig, ax = plt.subplots(figsize=(6, 4))
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)
ax.set_xlim(-5, 5); ax.set_ylim(-3.5, 3.5)
ax.set_aspect("equal"); ax.axis("off")
ax.set_title("Meiosis vs. Mitosis", color=WHITE, fontsize=11, pad=10)
ax.plot([0, 0], [-3, 3], color=GRAY, lw=1, ls="--", alpha=0.3)
ax.text(0, 3.1, "VS", ha="center", color=WHITE, fontsize=10, fontweight="bold")
# Mitosis
ax.text(-2.8, 3.1, "MITOSIS", ha="center", color=GREEN, fontsize=10, fontweight="bold")
ax.add_patch(plt.Circle((-2.8, 1.0), 1.1, fc="#16213e", ec=GREEN, lw=2))
ax.plot([-3.1, -3.1], [0.7, 1.3], color=MAT, lw=5, solid_capstyle="round", zorder=3)
ax.plot([-2.5, -2.5], [0.7, 1.3], color=PAT, lw=5, solid_capstyle="round", zorder=3)
for cx in [-3.6, -2.0]:
    ax.add_patch(plt.Circle((cx, -1.3), 0.6, fc="#071a07", ec=GREEN, lw=1.5))
    ax.text(cx, -1.3, "2n", ha="center", color=GREEN, fontsize=9, fontweight="bold")
ax.text(-2.8, -2.3, "2 identical diploid", ha="center", color=GREEN, fontsize=7)
# Meiosis
ax.text(2.8, 3.1, "MEIOSIS", ha="center", color=MAT, fontsize=10, fontweight="bold")
ax.add_patch(plt.Circle((2.8, 1.0), 1.1, fc="#16213e", ec=MAT, lw=2))
ax.plot([2.5, 2.5], [0.7, 1.3], color=MAT, lw=5, solid_capstyle="round", zorder=3)
ax.plot([3.1, 3.1], [0.7, 1.3], color=PAT, lw=5, solid_capstyle="round", zorder=3)
for dx in [-1.2, -0.4, 0.4, 1.2]:
    ax.add_patch(plt.Circle((2.8 + dx, -1.3), 0.38, fc="#1a070a", ec=MAT, lw=1.5))
    ax.text(2.8 + dx, -1.3, "n", ha="center", color=MAT, fontsize=8, fontweight="bold")
ax.text(2.8, -2.3, "4 unique haploid", ha="center", color=MAT, fontsize=7)
save(fig, "meiosis_mitosis")


# ── 3. Central Dogma (Translation) ───────────────────────────────────────
fig, ax = plt.subplots(figsize=(6, 4))
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)
ax.set_xlim(-1, 9); ax.set_ylim(-2, 3.5)
ax.set_aspect("equal"); ax.axis("off")
ax.set_title("Central Dogma — Translation (mRNA → Protein)", color=WHITE, fontsize=10, pad=10)
codons = ["AUG", "CUU", "UAC", "GGG", "CAU"]
aminos = ["Met", "Leu", "Tyr", "Gly", "His"]
colors = ["#9b59b6", "#1abc9c", "#e67e22", "#e74c3c", "#3498db"]
for i, (cod, aa, col) in enumerate(zip(codons, aminos, colors)):
    cx = i * 1.8
    r = mpatches.FancyBboxPatch((cx - 0.7, -0.3), 1.4, 0.6,
        boxstyle="round,pad=0.05", color="#1a5f3f", ec="#00ff99", lw=1.2)
    ax.add_patch(r)
    ax.text(cx, 0, cod, ha="center", va="center", color="#aaffaa", fontsize=9, fontweight="bold")
    c = plt.Circle((cx, 2.2), 0.4, fc=col, ec=WHITE, lw=1)
    ax.add_patch(c)
    ax.text(cx, 2.2, aa, ha="center", va="center", color=WHITE, fontsize=7, fontweight="bold")
    ax.annotate("", xy=(cx, 0.35), xytext=(cx, 1.75),
                arrowprops=dict(arrowstyle="-|>", color="#ff9999", lw=1))
    if i > 0:
        ax.plot([cx - 0.4 - 1.8, cx - 0.4], [2.2, 2.2], color=GRAY, lw=1.2)
ax.text(-0.5, -0.0, "mRNA", ha="right", color="#aaffaa", fontsize=8)
ax.text(-0.5, 2.2, "Protein", ha="right", color="#aaaaff", fontsize=8)
r = mpatches.FancyBboxPatch((codons.index("AUG") * 1.8 - 0.8, -0.55), 1.6, 1.1,
    boxstyle="round,pad=0.06", color="none", ec=GOLD, lw=2)
ax.add_patch(r)
ax.text(0, 0.75, "Ribosome", ha="center", color=GOLD, fontsize=7)
save(fig, "central_dogma")


# ── 4. Protein Folding ───────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(5, 4))
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)
ax.set_aspect("equal"); ax.axis("off")
ax.set_title("Protein Folding — Hydrophobic vs Hydrophilic", color=WHITE, fontsize=10, pad=10)
seq = "ACDEFGHIKLM"
hp  = ["H","P","P","P","H","P","P","H","P","H","H"]
rng = np.random.default_rng(42)
dirs = [(1,0),(-1,0),(0,1),(0,-1)]
pos = [(0,0)]; vis = {(0,0)}
for _ in range(len(seq)-1):
    x, y = pos[-1]
    nb = [(x+dx, y+dy) for dx, dy in dirs if (x+dx, y+dy) not in vis]
    if not nb:
        nb = [(x+dx, y+dy) for dx, dy in dirs]
    nxt = nb[rng.integers(len(nb))]
    pos.append(nxt); vis.add(nxt)
xs = [p[0] for p in pos]; ys = [p[1] for p in pos]
for i in range(len(xs)-1):
    ax.plot([xs[i], xs[i+1]], [ys[i], ys[i+1]], color=GRAY, lw=2)
for i, (aa, h) in enumerate(zip(seq, hp)):
    col = "#e74c3c" if h == "H" else "#3498db"
    c = plt.Circle((xs[i], ys[i]), 0.32, fc=col, ec=WHITE, lw=1)
    ax.add_patch(c)
    ax.text(xs[i], ys[i], aa, ha="center", va="center", color=WHITE, fontsize=8, fontweight="bold")
ax.text(xs[0], ys[0]+0.5, "N-term", ha="center", color=GOLD, fontsize=7)
ax.text(xs[-1], ys[-1]+0.5, "C-term", ha="center", color=GOLD, fontsize=7)
leg_h = mpatches.Patch(color="#e74c3c", label="Hydrophobic")
leg_p = mpatches.Patch(color="#3498db", label="Hydrophilic")
ax.legend(handles=[leg_h, leg_p], loc="lower left", facecolor="#16213e", edgecolor=WHITE,
          labelcolor=WHITE, fontsize=7)
margin = 1.2
ax.set_xlim(min(xs)-margin, max(xs)+margin)
ax.set_ylim(min(ys)-margin, max(ys)+margin)
save(fig, "protein_folding")


# ── 5. Osmosis / Diffusion ───────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(6, 4))
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)
ax.set_xlim(-1.5, 1.5); ax.set_ylim(-1.2, 1.2)
ax.set_aspect("equal"); ax.axis("off")
ax.set_title("Osmosis / Diffusion Simulator", color=WHITE, fontsize=11, pad=10)
ax.add_patch(mpatches.FancyBboxPatch((-1.4, -1.0), 1.4, 2.0,
    boxstyle="square,pad=0", color="#16213e"))
ax.add_patch(mpatches.FancyBboxPatch((0.0, -1.0), 1.4, 2.0,
    boxstyle="square,pad=0", color="#0f3460"))
ax.plot([0, 0], [-1.0, -0.25], color=CEL, lw=4)
ax.plot([0, 0], [0.25, 1.0], color=CEL, lw=4)
ax.text(0, -1.1, "Membrane", ha="center", color=CEL, fontsize=7)
rng2 = np.random.default_rng(7)
# left side (many particles)
lx = rng2.uniform(-1.3, -0.1, 40); ly = rng2.uniform(-0.9, 0.9, 40)
ax.scatter(lx, ly, c="#e74c3c", s=14, zorder=3, edgecolors="none")
# right side (few particles — mid diffusion)
rx = rng2.uniform(0.1, 1.3, 18); ry = rng2.uniform(-0.9, 0.9, 18)
ax.scatter(rx, ry, c="#3498db", s=14, zorder=3, edgecolors="none")
ax.text(-0.7, 0.95, "High conc.", ha="center", color="#ffaaaa", fontsize=7)
ax.text(0.7, 0.95, "Low conc.", ha="center", color="#aaaaff", fontsize=7)
ax.text(-0.7, -0.95, "Left: 40", ha="center", color="#e74c3c", fontsize=8)
ax.text(0.7, -0.95, "Right: 18", ha="center", color="#3498db", fontsize=8)
save(fig, "osmosis")


# ── 6. Study Sheet (use existing file or mini version) ───────────────────
fig, ax = plt.subplots(figsize=(5, 4))
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)
ax.set_xlim(-3, 3); ax.set_ylim(-2.5, 2.5)
ax.set_aspect("equal"); ax.axis("off")
ax.set_title("Crossing Over — Genetic Variation", color=WHITE, fontsize=10, pad=10)
# Draw crossing over diagram
for cy, c in [(0.5, MAT), (-0.5, PAT)]:
    ax.plot([-2, 2], [cy, cy], color=c, lw=8, solid_capstyle="round", zorder=2)
# Chiasma X
ax.plot([-0.3, 0.3], [0.5, -0.5], color=REC, lw=3, zorder=4)
ax.plot([0.3, -0.3], [0.5, -0.5], color=REC, lw=3, zorder=4)
ax.text(0, 1.2, "Chiasma", ha="center", color=REC, fontsize=9)
# Recombinant segments after
ax.plot([0.3, 2], [0.5, 0.5], color=REC, lw=8, solid_capstyle="round", zorder=3)
ax.plot([0.3, 2], [-0.5, -0.5], color=REC, lw=8, solid_capstyle="round", zorder=3)
# Labels
ax.text(-2.5, 0.5, "Maternal", ha="right", va="center", color=MAT, fontsize=8)
ax.text(-2.5, -0.5, "Paternal", ha="right", va="center", color=PAT, fontsize=8)
ax.text(2.5, 0.5, "Recombinant", ha="left", va="center", color=REC, fontsize=8)
ax.text(2.5, -0.5, "Recombinant", ha="left", va="center", color=REC, fontsize=8)
ax.text(0, -1.8, "Crossing over shuffles genes\nbetween maternal & paternal chromosomes",
        ha="center", color=GRAY, fontsize=8)
save(fig, "crossing_over")

print("\nAll screenshots saved to:", OUT)
