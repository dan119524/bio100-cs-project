const pptxgen = require("pptxgenjs");
const fs = require("fs");
const path = require("path");

const pres = new pptxgen();
pres.author = "Daniel Tewlde";
pres.title = "Coding Biology";

// Custom poster size (36x24 inches landscape)
pres.defineLayout({ name: "POSTER", width: 36, height: 24 });
pres.layout = "POSTER";

const slide = pres.addSlide();
slide.background = { color: "0D0D1A" };

const SS = "/Users/danieltewlde/bio100_cs_project/screenshots";

// ── Color Constants ──────────────────────────────────────────────────────
const GOLD   = "F5E642";
const WHITE  = "F0F0F0";
const GRAY   = "999999";
const MAT    = "E05252";
const PAT    = "4A9EDA";
const REC    = "A259D4";
const GREEN  = "3DDC84";
const CEL    = "00C4E8";
const DARK   = "111133";
const CARD   = "0F1A2E";

// ── Title Banner (top strip) ─────────────────────────────────────────────
slide.addShape(pres.shapes.RECTANGLE, {
  x: 0, y: 0, w: 36, h: 3.8,
  fill: { color: "090920" }
});

slide.addText("Coding Biology", {
  x: 1.0, y: 0.4, w: 34, h: 1.5,
  fontSize: 64, fontFace: "Georgia", color: GOLD,
  bold: true, align: "center", margin: 0
});

slide.addText("Visualizing Life's Processes Through Computer Science", {
  x: 1.0, y: 1.8, w: 34, h: 0.9,
  fontSize: 28, fontFace: "Calibri", color: WHITE,
  align: "center", margin: 0
});

slide.addText("Daniel Tewlde   |   Bio100   |   Computer Science Major", {
  x: 1.0, y: 2.7, w: 34, h: 0.7,
  fontSize: 20, fontFace: "Calibri", color: GRAY,
  align: "center", margin: 0
});

// ── Divider line under title ─────────────────────────────────────────────
slide.addShape(pres.shapes.LINE, {
  x: 2, y: 3.7, w: 32, h: 0,
  line: { color: GOLD, width: 2 }
});

// ── 6 Simulator Cards (2 rows x 3 columns) ──────────────────────────────
const cards = [
  {
    img: "cell_division.png",
    title: "Cell Division Simulator",
    bio: "Mitosis: One cell splits into two identical daughter cells through 6 stages — Interphase, Prophase, Metaphase, Anaphase, Telophase, Cytokinesis.",
    cs: "State machines, conditional rendering per animation frame, matplotlib FuncAnimation"
  },
  {
    img: "meiosis_mitosis.png",
    title: "Meiosis vs. Mitosis",
    bio: "Meiosis produces 4 unique haploid gametes (n). Crossing over at chiasmata and independent assortment create genetic variation.",
    cs: "Scene-based animation engine, static/dynamic artist pools, easing functions"
  },
  {
    img: "central_dogma.png",
    title: "Central Dogma — Translation",
    bio: "Information Flow: mRNA is read by ribosomes. tRNA delivers amino acids codon by codon. Protein chain grows until a stop codon.",
    cs: "Hash maps (codon table), string parsing, frame-by-frame animation logic"
  },
  {
    img: "protein_folding.png",
    title: "Protein Folding Visualizer",
    bio: "Structure & Function: Amino acid sequence determines fold shape. Hydrophobic residues cluster inward; hydrophilic face outward.",
    cs: "Self-avoiding walk algorithm, graph traversal, dictionary lookup for properties"
  },
  {
    img: "osmosis.png",
    title: "Osmosis / Diffusion",
    bio: "Particles move via Brownian motion across a semi-permeable membrane. Concentration equalizes from high → low over time.",
    cs: "Random number generation (numpy), collision detection, real-time particle simulation"
  },
  {
    img: "crossing_over.png",
    title: "Crossing Over & Variation",
    bio: "Non-sister chromatids swap segments at chiasmata during Prophase I. This shuffles maternal and paternal genes, creating recombinant chromosomes.",
    cs: "Color interpolation, multi-phase animation timing, layer management"
  }
];

const COL_W = 10.2;
const ROW_H = 9.2;
const START_X = 1.2;
const START_Y = 4.2;
const GAP_X = 0.6;
const GAP_Y = 0.6;

cards.forEach((card, i) => {
  const col = i % 3;
  const row = Math.floor(i / 3);
  const cx = START_X + col * (COL_W + GAP_X);
  const cy = START_Y + row * (ROW_H + GAP_Y);

  // Card background
  slide.addShape(pres.shapes.RECTANGLE, {
    x: cx, y: cy, w: COL_W, h: ROW_H,
    fill: { color: CARD },
    shadow: { type: "outer", blur: 8, offset: 3, angle: 135, color: "000000", opacity: 0.3 }
  });

  // Left accent bar
  slide.addShape(pres.shapes.RECTANGLE, {
    x: cx, y: cy, w: 0.12, h: ROW_H,
    fill: { color: GOLD }
  });

  // Screenshot image
  const imgPath = path.join(SS, card.img);
  if (fs.existsSync(imgPath)) {
    slide.addImage({
      path: imgPath,
      x: cx + 0.4, y: cy + 0.4, w: 9.4, h: 5.0,
      sizing: { type: "contain", w: 9.4, h: 5.0 }
    });
  }

  // Card title
  slide.addText(card.title, {
    x: cx + 0.4, y: cy + 5.5, w: 9.4, h: 0.65,
    fontSize: 20, fontFace: "Georgia", color: GOLD,
    bold: true, margin: 0
  });

  // Bio concept
  slide.addText([
    { text: "Biology: ", options: { bold: true, color: CEL } },
    { text: card.bio, options: { color: WHITE } }
  ], {
    x: cx + 0.4, y: cy + 6.2, w: 9.4, h: 1.4,
    fontSize: 14, fontFace: "Calibri", margin: 0
  });

  // CS technique
  slide.addText([
    { text: "CS Technique: ", options: { bold: true, color: GREEN } },
    { text: card.cs, options: { color: GRAY } }
  ], {
    x: cx + 0.4, y: cy + 7.7, w: 9.4, h: 1.2,
    fontSize: 13, fontFace: "Calibri", margin: 0
  });
});

// ── Bottom Bar ───────────────────────────────────────────────────────────
slide.addShape(pres.shapes.RECTANGLE, {
  x: 0, y: 23.0, w: 36, h: 1.0,
  fill: { color: "090920" }
});

slide.addText(
  "Built with Python, matplotlib, and numpy   |   All simulations are interactive and animated   |   Run: python3 main.py",
  {
    x: 1, y: 23.1, w: 34, h: 0.8,
    fontSize: 16, fontFace: "Calibri", color: GRAY,
    align: "center", margin: 0
  }
);

// ── Legend strip (right side of title area) ──────────────────────────────
const legItems = [
  { color: MAT, label: "Maternal" },
  { color: PAT, label: "Paternal" },
  { color: REC, label: "Recombinant" },
  { color: GREEN, label: "CS Technique" },
  { color: CEL, label: "Biology Concept" }
];

legItems.forEach((item, i) => {
  const lx = 27.5;
  const ly = 0.45 + i * 0.45;
  slide.addShape(pres.shapes.RECTANGLE, {
    x: lx, y: ly, w: 0.4, h: 0.25,
    fill: { color: item.color }
  });
  slide.addText(item.label, {
    x: lx + 0.55, y: ly, w: 2.5, h: 0.25,
    fontSize: 11, fontFace: "Calibri", color: GRAY,
    margin: 0
  });
});

// ── Save ─────────────────────────────────────────────────────────────────
const outPath = "/Users/danieltewlde/bio100_cs_project/poster.pptx";
pres.writeFile({ fileName: outPath }).then(() => {
  console.log("Poster saved to:", outPath);
});
