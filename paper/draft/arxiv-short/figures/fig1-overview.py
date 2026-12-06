#!/usr/bin/env python3
"""Draw Figure 1 (fig:overview): the six dataset-construction steps (top) and the evaluation framework (bottom).

Diagram only, no data. Step names and output files follow sections/03-benchmark/2-construction.tex;
the bottom row follows the outline of sections/04-framework (Nhóm 2): change it here if that section changes.

Usage (any directory): python fig1-overview.py [--out fig1-overview.pdf] [--png preview.png]
Needs matplotlib and the Times New Roman font (Vietnamese glyphs); fonts are embedded as TrueType (pdf.fonttype 42).
"""
from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
    "mathtext.fontset": "stix",
    "pdf.fonttype": 42,
    "font.size": 6.5,
})

W, H = 3.45, 2.42          # inches; one IEEE column is 3.5 in
STEP_FILL, STEP_EDGE = "#E8F0FA", "#3A6EA5"
EVAL_FILL, EVAL_EDGE = "#FDF1E3", "#C07A2C"
OUT_COLOR = "#444444"
ARROW = dict(arrowstyle="-|>", lw=0.7, color="#333333", mutation_scale=6, shrinkA=0, shrinkB=0)

STEPS = [  # (title, output files) — 2-construction.tex, steps 1..6
    ("1. Định nghĩa MR", "mr_spec.json"),
    ("2. Sinh cặp test $(t_a, t_b)$", "pairs.json, clean.json"),
    ("3. Thu độ phủ từng bên", "elements.npz"),
    ("4. Sinh mutant (Mull)", "population.json"),
    ("5. Chạy kill matrix", "mutants_all.json"),
    ("6. Kiểm định, đóng gói", "MANIFEST.sha256"),
]


def box(ax, x, y, w, h, title, sub=None, fill=STEP_FILL, edge=STEP_EDGE):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.04",
                                fc=fill, ec=edge, lw=0.7))
    if sub:
        ax.text(x + w / 2, y + h * 0.64, title, ha="center", va="center")
        ax.text(x + w / 2, y + h * 0.28, sub, ha="center", va="center", family="monospace", fontsize=5.2, color=OUT_COLOR)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center", linespacing=1.15)


def arrow(ax, x0, y0, x1, y1):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=ARROW)


def draw(out: Path, png: Path | None) -> None:
    fig = plt.figure(figsize=(W, H))
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis("off")

    # ---- (a) six construction steps, two rows of three
    ax.text(0.03, H - 0.08, "(a) Xây dựng một gói dữ liệu (Mục III)", fontweight="bold", va="top")
    bw, bh, gap = 1.02, 0.40, 0.155
    x0 = (W - 3 * bw - 2 * gap) / 2
    rows_y = [H - 0.66, H - 1.24]
    pos = [(x0 + (i % 3) * (bw + gap), rows_y[i // 3]) for i in range(6)]
    for (x, y), (t, f) in zip(pos, STEPS):
        box(ax, x, y, bw, bh, t, f)
    for i in (0, 1, 3, 4):
        (xa, ya), (xb, _) = pos[i], pos[i + 1]
        arrow(ax, xa + bw, ya + bh / 2, xb, ya + bh / 2)
    # step 3 -> step 4: down, left, down
    (x3, y3), (x4, y4) = pos[2], pos[3]
    ymid = (y3 + y4 + bh) / 2
    ax.plot([x3 + bw / 2, x3 + bw / 2, x4 + bw / 2], [y3, ymid, ymid], lw=0.7, color="#333333", solid_capstyle="butt")
    arrow(ax, x4 + bw / 2, ymid, x4 + bw / 2, y4 + bh)
    ax.text(W / 2, rows_y[1] - 0.09, "Cùng quy trình cho mọi hệ thống; chỉ bước 1--2 phụ thuộc miền.".replace("--", "–"),
            ha="center", va="top", fontsize=5.6, style="italic", color=OUT_COLOR)

    # ---- (b) evaluation framework
    yb_top = rows_y[1] - 0.30
    ax.plot([0.05, W - 0.05], [yb_top, yb_top], lw=0.4, color="#999999", ls=(0, (3, 2)))
    ax.text(0.03, yb_top - 0.06, "(b) Khung đánh giá (Mục IV)", fontweight="bold", va="top")
    h2, g2 = 0.34, 0.13
    ys = yb_top - 0.53          # centre line of the bottom row
    cols = [0.70, 0.78, 0.80, 0.62]
    x = (W - sum(cols) - 3 * g2) / 2
    xs = []
    for w in cols:
        xs.append(x)
        x += w + g2
    box(ax, xs[0], ys - h2 / 2, cols[0], h2, "Gói $\\rightarrow$ bộ test\n($k$ cặp, $m$ MR)", fill=EVAL_FILL, edge=EVAL_EDGE)
    hs = 0.27
    box(ax, xs[1], ys + 0.035, cols[1], hs, "Cách đo\n(độ phủ, MC, ...)", fill=EVAL_FILL, edge=EVAL_EDGE)
    box(ax, xs[1], ys - 0.035 - hs, cols[1], hs, "Đáp án\nmutation score", fill=EVAL_FILL, edge=EVAL_EDGE)
    box(ax, xs[2], ys - h2 / 2, cols[2], h2, "Meta-metric\n(Kendall $\\tau_b$, $\\Delta\\tau$)", fill=EVAL_FILL, edge=EVAL_EDGE)
    box(ax, xs[3], ys - h2 / 2, cols[3], h2, "Kết quả\n(Mục V)", fill=EVAL_FILL, edge=EVAL_EDGE)
    for yy in (ys + 0.035 + hs / 2, ys - 0.035 - hs / 2):
        arrow(ax, xs[0] + cols[0], ys, xs[1], yy)
        arrow(ax, xs[1] + cols[1], yy, xs[2], ys)
    arrow(ax, xs[2] + cols[2], ys, xs[3], ys)

    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, bbox_inches="tight", pad_inches=0.02)
    if png:
        fig.savefig(png, dpi=300, bbox_inches="tight", pad_inches=0.02)
    print(f"wrote {out}" + (f" and {png}" if png else ""))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=Path(__file__).resolve().with_suffix(".pdf"))
    ap.add_argument("--png", type=Path, default=None)
    a = ap.parse_args()
    draw(a.out, a.png)


if __name__ == "__main__":
    main()
