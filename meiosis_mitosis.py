"""
Meiosis vs Mitosis Animator — Bio100 CS Project (Polished)
7 scenes — press ENTER or RIGHT ARROW to advance. Voice narrates each scene fully.

  Scene 0 — Overview: Mitosis vs Meiosis side-by-side
  Scene 1 — Prophase I: synapsis + crossing over
  Scene 2 — Metaphase I: independent assortment
  Scene 3 — Anaphase I: homologs separate
  Scene 4 — Telophase I / Cytokinesis: 2 haploid cells
  Scene 5 — Meiosis II: both cells divide
  Scene 6 — Final: 4 unique haploid gametes + summary
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.animation import FuncAnimation
import subprocess
import threading
import os

# ── Palette ──────────────────────────────────────────────────────────────────
BG    = "#0d0d1a"
MAT   = "#e05252"
PAT   = "#4a9eda"
REC   = "#a259d4"
CEL   = "#00c4e8"
GOLD  = "#f5e642"
GRAY  = "#999999"
GREEN = "#3ddc84"
WHITE = "#f0f0f0"

# ── Scene data ───────────────────────────────────────────────────────────────
N_SCENES = 7
ANIM_FRAMES = 120  # frames per scene for animation

SCENE_TITLES = [
    "Overview: Mitosis vs. Meiosis",
    "Meiosis I — Prophase I",
    "Meiosis I — Metaphase I",
    "Meiosis I — Anaphase I",
    "Meiosis I — Telophase I & Cytokinesis",
    "Meiosis II",
    "Final Result",
]
SCENE_SUBTITLES = [
    "Two very different processes",
    "Synapsis & Crossing Over",
    "Independent Assortment",
    "Homologs Separate (Sister Chromatids Stay!)",
    "Two Haploid Cells Form",
    "Sister Chromatids Separate",
    "4 Genetically Unique Haploid Gametes",
]
SCENE_INFO = [
    "Mitosis → 2 identical diploid cells (2n)          Meiosis → 4 unique haploid cells (n)",
    "Homologs pair up (synapsis). Chromatids swap segments at chiasmata → recombinant chromosomes.",
    "Pairs line up randomly at the metaphase plate. Random orientation = independent assortment.",
    "Homologous chromosomes pulled to opposite poles. Key difference from mitosis!",
    "Nuclear membranes reform. Cytoplasm divides. Each cell is haploid (n) with duplicated chromosomes.",
    "Each haploid cell divides again. Sister chromatids are finally separated.",
    "Crossing over + independent assortment = millions of unique genetic combinations.",
]

# ── Voice Narration Scripts ──────────────────────────────────────────────────
NARRATION = [
    "Let's compare mitosis and meiosis. "
    "Mitosis produces two identical diploid cells, each with a full set of chromosomes. "
    "This is how your body grows and repairs itself. "
    "Meiosis, on the other hand, produces four unique haploid cells, called gametes. "
    "These are sperm and egg cells, each with half the chromosomes.",

    "Now we enter Prophase one of Meiosis. "
    "Homologous chromosomes, one from mom and one from dad, pair up in a process called synapsis. "
    "Then something amazing happens: crossing over. "
    "The chromatids exchange segments of DNA at points called chiasmata. "
    "This creates recombinant chromosomes, shown here in purple. "
    "This is one of the main sources of genetic variation.",

    "In Metaphase one, the homologous pairs line up at the metaphase plate. "
    "But here's the key: the orientation is completely random. "
    "Mom's chromosome could go to either side. "
    "This is called independent assortment, and it means each gamete gets a unique combination. "
    "With 23 pairs in humans, that's over 8 million possible arrangements.",

    "During Anaphase one, spindle fibers pull the homologous chromosomes to opposite poles. "
    "This is the critical difference from mitosis: "
    "the sister chromatids stay joined together. "
    "Only the homologs separate. "
    "Each pole now has one chromosome from each pair.",

    "In Telophase one, nuclear membranes reform around each set of chromosomes. "
    "The cytoplasm divides through cytokinesis. "
    "We now have two haploid daughter cells. "
    "Each cell has half the original number of chromosomes, "
    "but each chromosome still consists of two sister chromatids.",

    "Meiosis two is similar to mitosis. "
    "Both haploid cells divide again. "
    "This time, the sister chromatids finally separate. "
    "They line up at the metaphase plate, then get pulled to opposite poles. "
    "Note that these chromatids may not be identical, because of crossing over in Prophase one.",

    "And here's the final result: four genetically unique haploid cells. "
    "Each gamete contains 23 chromosomes in humans. "
    "No two are alike. "
    "The combination of crossing over and independent assortment generates "
    "millions of possible unique outcomes for each gamete. "
    "This genetic diversity is the foundation of sexual reproduction.",
]

# ── Voice Engine (uses pre-generated MP3 files) ─────────────────────────────
NARRATION_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "narration")
_voice_proc = [None]

def speak_intro_then_scene(scene_index):
    """Play intro first, then scene narration."""
    intro_path = os.path.join(NARRATION_DIR, "intro.mp3")
    scene_path = os.path.join(NARRATION_DIR, f"scene{scene_index}.mp3")
    def _play():
        stop_voice()
        try:
            if os.path.exists(intro_path):
                proc = subprocess.Popen(
                    ["afplay", intro_path],
                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
                )
                _voice_proc[0] = proc
                proc.wait()  # wait for intro to finish
            if os.path.exists(scene_path):
                proc = subprocess.Popen(
                    ["afplay", scene_path],
                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
                )
                _voice_proc[0] = proc
        except FileNotFoundError:
            pass
    threading.Thread(target=_play, daemon=True).start()

def speak_intro():
    """Play the intro MP3 (Daniel's introduction)."""
    mp3_path = os.path.join(NARRATION_DIR, "intro.mp3")
    if not os.path.exists(mp3_path):
        return
    def _play():
        stop_voice()
        try:
            proc = subprocess.Popen(
                ["afplay", mp3_path],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
            )
            _voice_proc[0] = proc
            proc.wait()  # wait for intro to finish before scene narration
        except FileNotFoundError:
            pass
    threading.Thread(target=_play, daemon=True).start()

def speak_scene(scene_index):
    """Play the pre-generated MP3 for this scene."""
    mp3_path = os.path.join(NARRATION_DIR, f"scene{scene_index}.mp3")
    if not os.path.exists(mp3_path):
        # Fallback to Mac voice if MP3 missing
        speak_text(NARRATION[scene_index])
        return
    def _play():
        stop_voice()
        try:
            _voice_proc[0] = subprocess.Popen(
                ["afplay", mp3_path],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
            )
        except FileNotFoundError:
            pass
    threading.Thread(target=_play, daemon=True).start()

def speak_text(text):
    """Fallback: Mac 'say' command."""
    def _speak():
        stop_voice()
        try:
            _voice_proc[0] = subprocess.Popen(
                ["say", "-v", "Samantha", "-r", "165", text],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
            )
        except FileNotFoundError:
            pass
    threading.Thread(target=_speak, daemon=True).start()

def stop_voice():
    if _voice_proc[0] and _voice_proc[0].poll() is None:
        _voice_proc[0].terminate()

# ── Helpers ───────────────────────────────────────────────────────────────────
def ease(t):
    return t * t * (3 - 2 * t)

def lerp(a, b, t):
    return a + (b - a) * t

def lerp_color(c1, c2, t):
    def h2r(h):
        h = h.lstrip("#")
        return [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    r1, g1, b1 = h2r(c1)
    r2, g2, b2 = h2r(c2)
    return (lerp(r1, r2, t), lerp(g1, g2, t), lerp(b1, b2, t))


# ════════════════════════════════════════════════════════════════════════════
def run():
    fig, ax = plt.subplots(figsize=(12, 7.5))
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    ax.set_xlim(-6.5, 6.5)
    ax.set_ylim(-4.5, 4.5)
    ax.set_aspect("equal")
    ax.axis("off")

    # ── State ─────────────────────────────────────────────────────────────────
    current_scene = [0]
    frame_counter = [0]       # counts up within current scene
    scene_built   = [False]   # whether static layer is built

    # ── Permanent UI ──────────────────────────────────────────────────────────
    title_txt = ax.text(0, 4.2, "", ha="center", va="center",
                        fontsize=13, color=WHITE, fontweight="bold")
    sub_txt   = ax.text(0, 3.7, "", ha="center", va="center",
                        fontsize=10, color=GOLD)
    info_txt  = ax.text(0, -4.1, "", ha="center", va="center",
                        fontsize=8, color=GRAY, style="italic")
    hint_txt  = ax.text(0, -4.35, "Press  ENTER  or  →  for next scene",
                        ha="center", va="center", fontsize=7, color="#555555")

    # Progress dots
    dot_artists = []
    for i in range(N_SCENES):
        dx = (i - (N_SCENES - 1) / 2) * 0.55
        dot = plt.Circle((dx, -3.7), 0.10, fc=GRAY, ec="none", zorder=10)
        ax.add_patch(dot)
        dot_artists.append(dot)

    # Legend
    for i, (color, lbl) in enumerate([(MAT, "Maternal"), (PAT, "Paternal"), (REC, "Recombinant")]):
        lx, ly = 4.5, -3.1 + i * 0.5
        ax.plot([lx - 0.3, lx + 0.3], [ly, ly], color=color, lw=4, solid_capstyle="round")
        ax.text(lx + 0.45, ly, lbl, color=GRAY, fontsize=7, va="center")

    # ── Artist pools ──────────────────────────────────────────────────────────
    static_pool  = []
    dynamic_pool = []

    def _remove(pool):
        for a in pool:
            try: a.remove()
            except: pass
        pool.clear()

    def sadd(a):
        static_pool.append(a); return a
    def dadd(a):
        dynamic_pool.append(a); return a

    # ── Drawing primitives ────────────────────────────────────────────────────
    def cell(cx, cy, r, ec=CEL, fc="#0d1b2a", lw=2, alpha=1.0, pool="static"):
        c = plt.Circle((cx, cy), r, fc=fc, ec=ec, lw=lw, alpha=alpha, zorder=1)
        ax.add_patch(c)
        (sadd if pool == "static" else dadd)(c)

    def chrom(cx, cy, length, color, lw=7, alpha=1.0, pool="dynamic"):
        l, = ax.plot([cx, cx], [cy - length/2, cy + length/2],
                     color=color, lw=lw, solid_capstyle="round", alpha=alpha, zorder=3)
        (sadd if pool == "static" else dadd)(l)

    def centromere(cx, cy, color, pool="dynamic"):
        d = plt.Circle((cx, cy), 0.07, fc="white", ec=color, lw=1.5, zorder=4)
        ax.add_patch(d)
        (sadd if pool == "static" else dadd)(d)

    def txt(x, y, s, color=WHITE, size=9, bold=False, pool="static", ha="center", va="center"):
        t = ax.text(x, y, s, ha=ha, va=va, color=color, fontsize=size,
                    fontweight="bold" if bold else "normal", zorder=6)
        (sadd if pool == "static" else dadd)(t)

    def dline(x1, y1, x2, y2, color=WHITE, lw=0.9, ls="--", alpha=0.4, pool="static"):
        l, = ax.plot([x1, x2], [y1, y2], color=color, lw=lw, ls=ls, alpha=alpha, zorder=2)
        (sadd if pool == "static" else dadd)(l)

    def sline(x1, y1, x2, y2, color=WHITE, lw=1.0, alpha=0.4, pool="dynamic"):
        l, = ax.plot([x1, x2], [y1, y2], color=color, lw=lw, ls="-", alpha=alpha, zorder=2)
        (sadd if pool == "static" else dadd)(l)

    def arrow(x1, y1, x2, y2, color=WHITE, lw=1.2):
        ann = ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                          arrowprops=dict(arrowstyle="->", color=color, lw=lw), zorder=5)
        sadd(ann)

    # ── KEY PRESS HANDLER ─────────────────────────────────────────────────────
    def on_key(event):
        if event.key in ("enter", "return", "right", " "):
            next_scene = current_scene[0] + 1
            if next_scene < N_SCENES:
                current_scene[0] = next_scene
                frame_counter[0] = 0
                scene_built[0] = False
        elif event.key in ("left", "backspace"):
            prev_scene = current_scene[0] - 1
            if prev_scene >= 0:
                current_scene[0] = prev_scene
                frame_counter[0] = 0
                scene_built[0] = False

    fig.canvas.mpl_connect("key_press_event", on_key)

    # ── ANIMATION LOOP ────────────────────────────────────────────────────────
    def draw(_):
        scene = current_scene[0]
        frame = frame_counter[0]
        t_raw = min(frame / ANIM_FRAMES, 1.0)
        t     = ease(t_raw)

        # Update dots
        for i, d in enumerate(dot_artists):
            d.set_facecolor(GOLD if i == scene else GRAY)
            d.radius = 0.13 if i == scene else 0.09

        # Scene change — build static + narrate
        if not scene_built[0]:
            _remove(dynamic_pool)
            _remove(static_pool)
            title_txt.set_text(SCENE_TITLES[scene])
            sub_txt.set_text(SCENE_SUBTITLES[scene])
            info_txt.set_text(SCENE_INFO[scene])
            if scene < N_SCENES - 1:
                hint_txt.set_text(f"Scene {scene + 1}/{N_SCENES}  —  Press ENTER or → for next")
            else:
                hint_txt.set_text(f"Scene {scene + 1}/{N_SCENES}  —  Final scene. Close window when done.")
            build_static(scene)
            if scene == 0:
                speak_intro_then_scene(0)
            else:
                speak_scene(scene)
            scene_built[0] = True

        # Animate within scene (cap at ANIM_FRAMES)
        _remove(dynamic_pool)
        build_dynamic(scene, t, t_raw)

        if frame < ANIM_FRAMES:
            frame_counter[0] += 1

    # ── Static builders ───────────────────────────────────────────────────────
    def build_static(scene):
        if scene == 0:
            txt(-3.5, 3.4, "MITOSIS", GREEN, 12, bold=True)
            cell(-3.5, 0.6, 1.5, ec=GREEN)
            chrom(-3.8, 0.6, 0.8, MAT, lw=7, pool="static")
            chrom(-3.2, 0.6, 0.8, PAT, lw=7, pool="static")
            cell(-4.5, -1.7, 0.85, ec=GREEN, fc="#071a07")
            cell(-2.5, -1.7, 0.85, ec=GREEN, fc="#071a07")
            chrom(-4.7, -1.7, 0.55, MAT, lw=5, pool="static")
            chrom(-4.3, -1.7, 0.55, PAT, lw=5, pool="static")
            chrom(-2.7, -1.7, 0.55, MAT, lw=5, pool="static")
            chrom(-2.3, -1.7, 0.55, PAT, lw=5, pool="static")
            txt(-4.5, -1.7, "2n", GREEN, 9, bold=True)
            txt(-2.5, -1.7, "2n", GREEN, 9, bold=True)
            txt(-3.5, -2.9, "2 identical\ndiploid cells", GREEN, 8)
            arrow(-3.9, -0.1, -4.4, -0.85)
            arrow(-3.1, -0.1, -2.5, -0.85)
            txt(3.5, 3.4, "MEIOSIS", MAT, 12, bold=True)
            cell(3.5, 0.6, 1.5, ec=MAT)
            chrom(3.2, 0.6, 0.8, MAT, lw=7, pool="static")
            chrom(3.8, 0.6, 0.8, PAT, lw=7, pool="static")
            for dx in [-1.5, -0.5, 0.5, 1.5]:
                cell(3.5 + dx, -1.9, 0.45, ec=MAT, fc="#1a070a")
                txt(3.5 + dx, -1.9, "n", MAT, 9, bold=True)
            txt(3.5, -2.9, "4 unique\nhaploid cells", MAT, 8)
            dline(0, -3.5, 0, 3.6, color=WHITE, lw=1.5, alpha=0.15)
            txt(0, 3.3, "VS", WHITE, 11, bold=True)

        elif scene == 1:
            cell(0, 0, 3.0)
            txt(-1.5, 2.7, "Pair 1 (longer)", GRAY, 7)
            txt(1.5, 2.7, "Pair 2 (shorter)", GRAY, 7)

        elif scene == 2:
            cell(0, 0, 3.0)
            dline(-2.8, 0, 2.8, 0, color=GOLD, lw=1.8, alpha=0.6)
            txt(3.15, 0, "Metaphase\nPlate", GOLD, 7)

        elif scene == 3:
            cell(0, 0, 3.1)
            dline(-2.9, 0, 2.9, 0, color=WHITE, lw=0.7, alpha=0.2)

        elif scene == 4:
            pass

        elif scene == 5:
            txt(-2.8, -2.6, "Cell 1", GRAY, 8)
            txt(2.8, -2.6, "Cell 2", GRAY, 8)

        elif scene == 6:
            for i, (cx, col1, col2) in enumerate([
                (-4.5, MAT, PAT), (-1.5, MAT, REC), (1.5, REC, PAT), (4.5, REC, REC)
            ]):
                cell(cx, 1.1, 0.9, ec=CEL, fc="#060614")
                chrom(cx - 0.22, 1.1, 0.65, col1, lw=6, pool="static")
                chrom(cx + 0.22, 1.1, 0.55, col2, lw=6, pool="static")
                centromere(cx - 0.22, 1.1, col1, pool="static")
                centromere(cx + 0.22, 1.1, col2, pool="static")
                txt(cx, 1.1, "n", WHITE, 9, bold=True)
                txt(cx, -0.1, f"Gamete {i+1}", GRAY, 8)
            box = ax.text(0, -1.5,
                "Mitosis    →    2 identical  diploid  cells  (2n)\n"
                "Meiosis  →    4 unique     haploid  cells  (n)",
                ha="center", va="center", color=WHITE, fontsize=9.5,
                bbox=dict(boxstyle="round,pad=0.55", fc="#111133", ec=GOLD, lw=1.8), zorder=7)
            sadd(box)
            txt(0, -2.8, "Crossing over  +  Independent assortment  =  Genetic diversity",
                REC, 8.5, bold=True)

    # ── Dynamic builders ──────────────────────────────────────────────────────
    def build_dynamic(scene, t, t_raw):
        if scene == 0:
            pass

        elif scene == 1:
            for cx, base_y, length, col_mat, col_pat, do_cross in [
                (-1.4, 0.3, 1.0, MAT, PAT, True),
                (1.4, -0.2, 0.75, MAT, PAT, False),
            ]:
                sep = lerp(1.0, 0.28, min(t / 0.4, 1.0))
                chrom(cx - sep, base_y, length, col_mat, lw=7)
                chrom(cx + sep, base_y, length, col_pat, lw=7)
                centromere(cx - sep, base_y, col_mat)
                centromere(cx + sep, base_y, col_pat)
                if do_cross and t > 0.4:
                    ct = ease(min((t_raw - 0.4) / 0.3, 1.0))
                    chiasma_y = base_y + 0.15
                    sline(cx - 0.28, chiasma_y + 0.3, cx + lerp(0, 0.28, ct), chiasma_y - 0.3,
                          color=REC, lw=2.5, alpha=ct)
                    sline(cx + 0.28, chiasma_y + 0.3, cx - lerp(0, 0.28, ct), chiasma_y - 0.3,
                          color=REC, lw=2.5, alpha=ct)
                    txt(cx, chiasma_y + 0.65, "Chiasma", REC, 7, pool="dynamic")
                if do_cross and t > 0.7:
                    st = ease(min((t_raw - 0.7) / 0.3, 1.0))
                    chrom(cx - 0.28, base_y + length * 0.25, length * 0.5,
                          lerp_color(MAT, REC, st), lw=7)
                    chrom(cx + 0.28, base_y + length * 0.25, length * 0.5,
                          lerp_color(PAT, REC, st), lw=7)
                    txt(cx, -2.2, "Recombinant\nchromosomes", REC, 7.5, pool="dynamic")

        elif scene == 2:
            for cx, c_top, c_bot in [(-0.9, MAT, REC), (0.9, PAT, MAT)]:
                top_y = lerp(1.8, 0.65, t)
                bot_y = lerp(-1.8, -0.65, t)
                chrom(cx, top_y, 0.75, c_top, lw=7)
                chrom(cx, bot_y, 0.65, c_bot, lw=7)
                centromere(cx, top_y, c_top)
                centromere(cx, bot_y, c_bot)
                if t > 0.35:
                    ft = ease((t_raw - 0.35) / 0.65)
                    for pole_y in [2.7, -2.7]:
                        sline(cx, top_y if pole_y > 0 else bot_y, cx * 0.05, pole_y,
                              color=WHITE, lw=0.7, alpha=0.22 * ft)
            if t > 0.6:
                txt(0, 2.9, "Random orientation →", GOLD, 8, pool="dynamic")
                txt(0, -2.9, "↑  Independent assortment", GOLD, 8, pool="dynamic")

        elif scene == 3:
            pull = lerp(0, 1.55, t)
            for cx, c_up, c_dn in [(-0.9, MAT, REC), (0.9, PAT, MAT)]:
                chrom(cx, pull + 0.45, 0.7, c_up, lw=7)
                chrom(cx, -pull - 0.45, 0.65, c_dn, lw=7)
                centromere(cx, pull + 0.45, c_up)
                centromere(cx, -pull - 0.45, c_dn)
                alpha_f = max(0, 1 - t * 1.2)
                sline(cx, pull + 0.45, cx * 0.05, 2.8, WHITE, 0.7, alpha_f)
                sline(cx, -pull - 0.45, cx * 0.05, -2.8, WHITE, 0.7, alpha_f)
            if t > 0.5:
                txt(0, 3.1, "⬆ Pole 1", GRAY, 8, pool="dynamic")
                txt(0, -3.1, "⬇ Pole 2", GRAY, 8, pool="dynamic")
                txt(-3.8, 0, "Sister chromatids\nstay joined!", WHITE, 7.5, pool="dynamic")

        elif scene == 4:
            sep = lerp(0.2, 1.5, t)
            r = lerp(0.5, 1.3, t)
            pinch = max(0, 1.0 - t * 2.2)
            for sign, _, c1, c2 in [(1, 0, MAT, PAT), (-1, 0, REC, MAT)]:
                cy = sign * (sep + r * 0.5)
                cell(0, cy, r, ec=CEL, pool="dynamic")
                chrom(-0.25, cy, r * 0.55, c1, lw=6)
                chrom(0.25, cy, r * 0.50, c2, lw=6)
                centromere(-0.25, cy, c1)
                centromere(0.25, cy, c2)
                if t > 0.5:
                    txt(0, sign * (sep + r + 0.35), "n  (haploid)", CEL, 8, pool="dynamic")
            if pinch > 0:
                dline(-lerp(2.5, 0, t * 1.5), 0, lerp(2.5, 0, t * 1.5), 0,
                      color=WHITE, lw=2.5, alpha=pinch, pool="dynamic")

        elif scene == 5:
            for cx, c1, c2 in [(-2.9, MAT, PAT), (2.9, REC, MAT)]:
                r = lerp(1.25, 0.75, t)
                cell(cx, 0, r + 0.1, ec=CEL, pool="dynamic")
                if t < 0.45:
                    mt = ease(t / 0.45)
                    cy_top = lerp(0.7, 0.0, mt)
                    cy_bot = -lerp(0.7, 0.0, mt)
                    chrom(cx - 0.28, cy_top, 0.6, c1, lw=6)
                    chrom(cx + 0.28, cy_top, 0.5, c2, lw=6)
                    chrom(cx - 0.28, cy_bot, 0.6, c1, lw=6, alpha=0.45)
                    chrom(cx + 0.28, cy_bot, 0.5, c2, lw=6, alpha=0.45)
                    centromere(cx - 0.28, cy_top, c1)
                    centromere(cx + 0.28, cy_top, c2)
                    dline(cx - r, 0, cx + r, 0, color=GOLD, lw=1.2, alpha=0.45 * mt, pool="dynamic")
                else:
                    at = ease((t_raw - 0.45) / 0.55)
                    pull2 = lerp(0.0, 0.85, at)
                    chrom(cx - 0.28, pull2, 0.6, c1, lw=6)
                    chrom(cx + 0.28, pull2, 0.5, c2, lw=6)
                    chrom(cx - 0.28, -pull2, 0.6, c1, lw=6)
                    chrom(cx + 0.28, -pull2, 0.5, c2, lw=6)
                    centromere(cx - 0.28, pull2, c1)
                    centromere(cx + 0.28, pull2, c2)
                    centromere(cx - 0.28, -pull2, c1)
                    centromere(cx + 0.28, -pull2, c2)
                if t > 0.7:
                    txt(cx, r + 0.35, "Dividing…", GOLD, 7.5, pool="dynamic")

        elif scene == 6:
            pass

    # ── Run ───────────────────────────────────────────────────────────────────
    ani = FuncAnimation(fig, draw, frames=None, interval=50, repeat=True, cache_frame_data=False)

    def on_close(event):
        stop_voice()
    fig.canvas.mpl_connect("close_event", on_close)

    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.show()
    stop_voice()


if __name__ == "__main__":
    run()
