"""Anscombe's Quartet (1973) — four datasets with identical summary statistics.

Prints exact computed statistics for all four datasets (verifying x̄ = 9.00, ȳ = 7.50,
s_x = 3.32, s_y = 2.03, r = 0.816, and least-squares line y = 3.00 + 0.500x to 3 s.f.)
and writes a 2x2 light/dark-safe SVG (`scatter-anscombe-quartet.svg`) beside this script.

Run:  python3 anscombe-lab.py
"""
import os
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))

# Canonical Vault semantic palette (AGENTS.md §8)
GREY = "#888888"
BLUE = "#2563eb"
PURPLE = "#7c3aed"
GREEN = "#059669"
RED = "#dc2626"
AMBER = "#f59e0b"
TEAL = "#0891b2"

plt.rcParams.update({
    "text.color": GREY,
    "axes.labelcolor": GREY,
    "axes.edgecolor": GREY,
    "xtick.color": GREY,
    "ytick.color": GREY,
    "font.size": 10,
    "svg.fonttype": "none",
    "font.family": "DejaVu Sans",
})

# Exact datasets from F. J. Anscombe (1973), "Graphs in Statistical Analysis",
# The American Statistician, 27(1), 17-21.
DATASETS = [
    (
        "I · Linear with noise",
        BLUE,
        np.array([10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5], dtype=float),
        np.array([8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68], dtype=float),
        None,
        "Model appropriate",
    ),
    (
        "II · Smooth curve (quadratic)",
        PURPLE,
        np.array([10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5], dtype=float),
        np.array([9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74], dtype=float),
        None,
        "Linear fit underfits curve",
    ),
    (
        "III · Tight line + 1 outlier",
        AMBER,
        np.array([10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5], dtype=float),
        np.array([7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73], dtype=float),
        (13.0, 12.74, "Outlier pulls slope up"),
        "True line is gentler",
    ),
    (
        "IV · Vertical stack + 1 leverage point",
        TEAL,
        np.array([8, 8, 8, 8, 8, 8, 8, 19, 8, 8, 8], dtype=float),
        np.array([6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89], dtype=float),
        (19.0, 12.50, "Single leverage point\ncreates the entire slope"),
        "No trend without x = 19",
    ),
]


def save_svg(fig, name: str):
    path = os.path.join(HERE, name)
    fig.savefig(path, format="svg", transparent=True, bbox_inches="tight")
    plt.close(fig)
    with open(path, "r", encoding="utf-8") as f:
        s = f.read()
    s = re.sub(r'<svg([^>]*?) width="[^"]*" height="[^"]*"', r'<svg\1 width="100%"', s, count=1)
    s = s.replace('style="fill: #ffffff"', 'style="fill: none"')
    with open(path, "w", encoding="utf-8") as f:
        f.write(s)
    print(f"  wrote {path}")


def main():
    print("=== Anscombe's Quartet (1973) Summary Verification ===")
    print(f"{'Dataset':38s} | {'x̄':>5} | {'ȳ':>5} | {'s_x':>5} | {'s_y':>5} | {'r':>6} | {'OLS line':>17}")
    for title, _, x, y, _, _ in DATASETS:
        xm, ym = x.mean(), y.mean()
        sx, sy = x.std(ddof=1), y.std(ddof=1)
        r = np.corrcoef(x, y)[0, 1]
        slope, intercept = np.polyfit(x, y, 1)
        print(f"{title:38s} | {xm:5.2f} | {ym:5.2f} | {sx:5.2f} | {sy:5.2f} | {r:6.3f} | y = {intercept:.2f} + {slope:.3f}x")
        assert abs(xm - 9.0) < 1e-9
        assert abs(ym - 7.50) < 0.005
        assert abs(sx - 3.3166) < 0.002
        assert abs(sy - 2.031) < 0.003
        assert abs(r - 0.816) < 0.001
        assert abs(slope - 0.500) < 0.001
        assert abs(intercept - 3.00) < 0.005

    fig, axes = plt.subplots(2, 2, figsize=(9.2, 6.4), sharex=True, sharey=True)
    fig.patch.set_alpha(0.0)
    x_grid = np.linspace(2.5, 20.0, 100)

    for ax, (title, color, x, y, highlight, note) in zip(axes.flat, DATASETS):
        ax.patch.set_alpha(0.0)
        slope, intercept = np.polyfit(x, y, 1)

        ax.grid(True, linestyle=":", linewidth=0.75, color=GREY, alpha=0.35)
        ax.set_axisbelow(True)

        # Identical OLS line in every panel
        ax.plot(x_grid, intercept + slope * x_grid, color=RED, linestyle="--", linewidth=1.7, alpha=0.85,
                label="y = 3.00 + 0.500x")

        # Mean point cross (9.0, 7.5)
        ax.scatter([9.0], [7.5], marker="+", s=95, color=GREEN, linewidths=1.8, zorder=4)

        # Scatter points
        ax.scatter(x, y, s=42, color=color, edgecolors="none", alpha=0.92, zorder=5)

        if highlight is not None:
            hx, hy, htext = highlight
            ax.scatter([hx], [hy], s=115, facecolors="none", edgecolors=RED, linewidths=1.8, zorder=6)
            if hx < 15:
                ax.annotate(htext, xy=(hx, hy), xytext=(5.2, 12.1),
                            fontsize=8.5, color=GREY,
                            arrowprops=dict(arrowstyle="->", color=RED, lw=1.1, shrinkA=2, shrinkB=5))
            else:
                ax.annotate(htext, xy=(hx, hy), xytext=(10.2, 11.1),
                            fontsize=8.5, color=GREY,
                            arrowprops=dict(arrowstyle="->", color=RED, lw=1.1, shrinkA=2, shrinkB=5))

        ax.set_title(title, fontsize=10.5, pad=6, color=GREY)
        ax.text(0.97, 0.08, note, transform=ax.transAxes, ha="right", va="bottom",
                fontsize=8.6, style="italic", color=GREY)
        ax.set_xlim(2.5, 20.5)
        ax.set_ylim(2.0, 14.2)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    axes[1, 0].set_xlabel("x", fontsize=10.5)
    axes[1, 1].set_xlabel("x", fontsize=10.5)
    axes[0, 0].set_ylabel("y", fontsize=10.5)
    axes[1, 0].set_ylabel("y", fontsize=10.5)

    fig.suptitle(
        "Anscombe's Quartet — Identical Statistics, Four Completely Different Worlds\n"
        "All four panels:  x̄ = 9.00,  ȳ = 7.50,  s(x) = 3.32,  s(y) = 2.03,  r = 0.816,  ŷ = 3.00 + 0.500x  (+ marks mean point)",
        fontsize=10.6, color=GREY, y=0.985,
    )
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    save_svg(fig, "scatter-anscombe-quartet.svg")


if __name__ == "__main__":
    main()
