"""
Osmosis / Diffusion Simulator — Bio100 CS Project
Simulates particles moving across a semi-permeable membrane via Brownian motion.
Left side starts with high concentration; particles diffuse to the right.
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation

# Simulation parameters
N_PARTICLES = 120       # total number of particles
MEMBRANE_X = 0.0       # x position of membrane
GAP_Y = 0.25           # half-height of gap in membrane
STEP_SIZE = 0.03        # Brownian motion step size
BOUNDS = (-1.4, 1.4, -1.0, 1.0)  # xmin, xmax, ymin, ymax
PARTICLE_COLOR_LEFT = "#e74c3c"   # red — high concentration side
PARTICLE_COLOR_RIGHT = "#3498db"  # blue — low concentration side


def run():
    rng = np.random.default_rng(7)

    # Start all particles on the left side
    px = rng.uniform(BOUNDS[0] + 0.05, MEMBRANE_X - 0.05, N_PARTICLES)
    py = rng.uniform(BOUNDS[2] + 0.05, BOUNDS[3] - 0.05, N_PARTICLES)

    fig, ax = plt.subplots(figsize=(9, 6))
    fig.patch.set_facecolor("#1a1a2e")
    ax.set_facecolor("#1a1a2e")
    ax.set_xlim(BOUNDS[0], BOUNDS[1])
    ax.set_ylim(BOUNDS[2] - 0.25, BOUNDS[3])
    ax.set_aspect("equal")
    ax.axis("off")
    fig.suptitle("Osmosis / Diffusion Simulator", color="white", fontsize=14, y=0.98)

    # Background zones
    left_bg = patches.FancyBboxPatch(
        (BOUNDS[0], BOUNDS[2]), MEMBRANE_X - BOUNDS[0], BOUNDS[3] - BOUNDS[2],
        boxstyle="square,pad=0", color="#16213e", zorder=0)
    right_bg = patches.FancyBboxPatch(
        (MEMBRANE_X, BOUNDS[2]), BOUNDS[1] - MEMBRANE_X, BOUNDS[3] - BOUNDS[2],
        boxstyle="square,pad=0", color="#0f3460", zorder=0)
    ax.add_patch(left_bg)
    ax.add_patch(right_bg)

    # Membrane: two segments with a gap in the middle
    membrane_color = "#00b4d8"
    membrane_lw = 4
    ax.plot([MEMBRANE_X, MEMBRANE_X], [BOUNDS[2], -GAP_Y],
            color=membrane_color, lw=membrane_lw, zorder=2)
    ax.plot([MEMBRANE_X, MEMBRANE_X], [GAP_Y, BOUNDS[3]],
            color=membrane_color, lw=membrane_lw, zorder=2)
    ax.text(MEMBRANE_X, BOUNDS[2] - 0.05, "Semi-permeable\nMembrane",
            ha="center", va="top", color=membrane_color, fontsize=8)

    # Zone labels
    ax.text(BOUNDS[0] + 0.05, BOUNDS[3] - 0.05, "High Concentration",
            ha="left", va="top", color="#ffaaaa", fontsize=9)
    ax.text(MEMBRANE_X + 0.05, BOUNDS[3] - 0.05, "Low Concentration",
            ha="left", va="top", color="#aaaaff", fontsize=9)

    # Particle scatter
    colors = [PARTICLE_COLOR_LEFT] * N_PARTICLES
    scatter = ax.scatter(px, py, c=colors, s=22, zorder=3, edgecolors="none")

    # Counters
    left_count_text = ax.text(BOUNDS[0] + 0.05, BOUNDS[2] - 0.1, "",
                               color=PARTICLE_COLOR_LEFT, fontsize=10)
    right_count_text = ax.text(MEMBRANE_X + 0.05, BOUNDS[2] - 0.1, "",
                                color=PARTICLE_COLOR_RIGHT, fontsize=10)

    def update(_):
        nonlocal px, py

        # Brownian motion
        dx = rng.normal(0, STEP_SIZE, N_PARTICLES)
        dy = rng.normal(0, STEP_SIZE, N_PARTICLES)

        new_px = px + dx
        new_py = py + dy

        for i in range(N_PARTICLES):
            # Bounce off outer walls
            if new_px[i] < BOUNDS[0]:
                new_px[i] = BOUNDS[0]
            if new_px[i] > BOUNDS[1]:
                new_px[i] = BOUNDS[1]
            if new_py[i] < BOUNDS[2]:
                new_py[i] = BOUNDS[2]
            if new_py[i] > BOUNDS[3]:
                new_py[i] = BOUNDS[3]

            # Membrane collision — only pass if through the gap
            crossing = (px[i] < MEMBRANE_X <= new_px[i] or
                        px[i] > MEMBRANE_X >= new_px[i])
            if crossing and abs(new_py[i]) > GAP_Y:
                new_px[i] = px[i]  # block — bounce back

        px = new_px
        py = new_py

        # Update colors based on which side particle is on
        new_colors = [PARTICLE_COLOR_LEFT if x < MEMBRANE_X
                      else PARTICLE_COLOR_RIGHT for x in px]
        scatter.set_offsets(np.column_stack([px, py]))
        scatter.set_color(new_colors)

        # Update counters
        left_n = sum(1 for x in px if x < MEMBRANE_X)
        right_n = N_PARTICLES - left_n
        left_count_text.set_text(f"Left: {left_n} particles")
        right_count_text.set_text(f"Right: {right_n} particles")

        return scatter, left_count_text, right_count_text

    ani = FuncAnimation(fig, update, frames=400, interval=30,
                        blit=True, repeat=False)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    run()
