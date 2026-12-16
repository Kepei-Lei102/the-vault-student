"""Cambridge 9702 Paper 5 — Error Bars and the Worst Acceptable Line (WAL).

Models an authentic spring-mass oscillation experiment with unknown holder mass m0:
    T = 2 * pi * sqrt((m + m0) / k)   ==>   T^2 = (4 * pi^2 / k) * m + (4 * pi^2 * m0 / k)

Computes exact propagated uncertainties in T^2, fits the Line of Best Fit (LOBF),
computes the steepest feasible Worst Acceptable Line (WAL) that passes through EVERY
error bar, verifies all Paper 5 arithmetic (gradient, intercept, k, m0 and their
absolute/percentage uncertainties), and emits `recording-paper5-wal.svg`.

Run:  python3 paper5-wal-lab.py
"""
import math
import os
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))

# Canonical Vault semantic palette (AGENTS.md §8: #888 text, transparent bg)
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
    "font.size": 10.5,
    "svg.fonttype": "none",
    "font.family": "DejaVu Sans",
})

# Experimental readings: added slotted mass m (kg) and period T (s) with ΔT = ±0.02 s
# Underlying physical system: k ≈ 24.0 N/m, holder mass m0 ≈ 0.080 kg
M = np.array([0.100, 0.200, 0.300, 0.400, 0.500, 0.600])
T = np.array([0.55, 0.68, 0.79, 0.89, 0.98, 1.07])
DT = 0.02  # absolute uncertainty in period T (s)

# Exact Paper 5 half-range calculation for T^2:
# Δ(T^2) = ((T + ΔT)^2 - (T - ΔT)^2) / 2 = 2 * T * ΔT
T2 = np.round(T ** 2, 3)
DT2 = np.round(0.5 * ((T + DT) ** 2 - (T - DT) ** 2), 3)


def check_all_bars(m_slope: float, c_int: float, xs: np.ndarray, ys: np.ndarray, dys: np.ndarray, tol: float = 1e-9) -> bool:
    preds = m_slope * xs + c_int
    return bool(np.all((preds >= ys - dys - tol) & (preds <= ys + dys + tol)))


def find_extremal_lines(xs: np.ndarray, ys: np.ndarray, dys: np.ndarray):
    """Find the steepest and shallowest lines passing through ALL vertical error bars.

    By linear programming geometry, an extremal feasible line passes through at least
    two error-bar endpoints (one bottom endpoint and one top endpoint).
    """
    n = len(xs)
    candidates = []
    for i in range(n):
        for j in range(i + 1, n):
            for yi in (ys[i] - dys[i], ys[i] + dys[i]):
                for yj in (ys[j] - dys[j], ys[j] + dys[j]):
                    slope = (yj - yi) / (xs[j] - xs[i])
                    intercept = yi - slope * xs[i]
                    if check_all_bars(slope, intercept, xs, ys, dys, tol=1e-6):
                        candidates.append((slope, intercept, i, j, yi, yj))
    assert candidates, "No straight line passes through all error bars!"
    steepest = max(candidates, key=lambda t: t[0])
    shallowest = min(candidates, key=lambda t: t[0])
    return steepest, shallowest


def save_svg(fig, name: str):
    path = os.path.join(HERE, name)
    fig.savefig(path, format="svg", transparent=True, bbox_inches="tight")
    plt.close(fig)
    with open(path, "r", encoding="utf-8") as f:
        s = f.read()
    # Root <svg> must have width="100%" + viewBox and NO height attribute
    s = re.sub(r'<svg([^>]*?) width="[^"]*" height="[^"]*"', r'<svg\1 width="100%"', s, count=1)
    # Remove opaque figure/axes patch fills if any slipped through
    s = s.replace('style="fill: #ffffff"', 'style="fill: none"')
    with open(path, "w", encoding="utf-8") as f:
        f.write(s)
    print(f"  wrote {path}")


def main():
    # Line of Best Fit (ordinary least squares; visually balanced through all error bars)
    g_best, c_best = np.polyfit(M, T2, 1)
    assert check_all_bars(g_best, c_best, M, T2, DT2), "LOBF missed an error bar!"

    steepest, shallowest = find_extremal_lines(M, T2, DT2)
    g_steep, c_steep, i_s, j_s, yi_s, yj_s = steepest
    g_shall, c_shall, i_h, j_h, yi_h, yj_h = shallowest

    # Cambridge 9702 Paper 5: pick one WAL (here the steepest feasible line)
    dg_p5 = abs(g_steep - g_best)
    dc_p5 = abs(c_steep - c_best)

    # IB Physics comparison: half the range between steepest and shallowest
    dg_ib = 0.5 * (g_steep - g_shall)
    dc_ib = 0.5 * abs(c_shall - c_steep)

    # Derive physical constants k and m0
    four_pi2 = 4.0 * math.pi ** 2
    k_val = four_pi2 / g_best
    dk_p5 = k_val * (dg_p5 / g_best)
    m0_val = c_best / g_best
    dm0_p5 = m0_val * ((dc_p5 / c_best) + (dg_p5 / g_best))

    print("=== 9702 Paper 5 Data Table ===")
    print(f"{'m / kg':>8} | {'T / s':>6} | {'T^2 / s^2':>10} | {'Δ(T^2) / s^2':>13} | {'Range':>17}")
    for m_i, t_i, t2_i, dt2_i in zip(M, T, T2, DT2):
        print(f"{m_i:8.3f} | {t_i:6.2f} | {t2_i:10.3f} | {dt2_i:13.3f} | [{t2_i - dt2_i:.3f}, {t2_i + dt2_i:.3f}]")

    print("\n=== Lines ===")
    print(f"LOBF      : G = {g_best:.4f} s^2/kg,  c = {c_best:.4f} s^2")
    print(f"WAL steep : G = {g_steep:.4f} s^2/kg,  c = {c_steep:.4f} s^2  (pins idx {i_s}->{j_s}: ({M[i_s]:.2f},{yi_s:.3f}) to ({M[j_s]:.2f},{yj_s:.3f}))")
    print(f"WAL shall : G = {g_shall:.4f} s^2/kg,  c = {c_shall:.4f} s^2  (pins idx {i_h}->{j_h}: ({M[i_h]:.2f},{yi_h:.3f}) to ({M[j_h]:.2f},{yj_h:.3f}))")

    print("\n=== Uncertainties ===")
    print(f"Paper 5 (steepest WAL): ΔG = {dg_p5:.4f} s^2/kg ({100*dg_p5/g_best:.1f}%),  Δc = {dc_p5:.4f} s^2 ({100*dc_p5/c_best:.1f}%)")
    print(f"IB max-min half-range : ΔG = {dg_ib:.4f} s^2/kg ({100*dg_ib/g_best:.1f}%),  Δc = {dc_ib:.4f} s^2 ({100*dc_ib/c_best:.1f}%)")

    print("\n=== Physical Constants ===")
    print(f"k  = 4*pi^2 / G = {k_val:.2f} ± {dk_p5:.2f} N/m  (≈ {k_val:.1f} ± {dk_p5:.1f} N/m)")
    print(f"m0 = c / G      = {m0_val:.4f} ± {dm0_p5:.4f} kg  (≈ {m0_val*1000:.0f} ± {dm0_p5*1000:.0f} g)")

    # --- Plot publication-grade transparent light/dark SVG ---
    fig, ax = plt.subplots(figsize=(8.6, 5.4))
    fig.patch.set_alpha(0.0)
    ax.patch.set_alpha(0.0)

    x_line = np.linspace(0.0, 0.66, 200)
    y_best = g_best * x_line + c_best
    y_steep = g_steep * x_line + c_steep
    y_shall = g_shall * x_line + c_shall

    # Translucent feasible wedge between steepest and shallowest lines
    ax.fill_between(
        x_line,
        np.minimum(y_steep, y_shall),
        np.maximum(y_steep, y_shall),
        color=AMBER,
        alpha=0.11,
        label="Feasible corridor (all error bars)",
    )

    # Subtle grid
    ax.grid(True, which="major", linestyle=":", linewidth=0.8, color=GREY, alpha=0.35)
    ax.set_axisbelow(True)

    # Shallowest line (faint reference)
    ax.plot(x_line, y_shall, color=TEAL, linestyle=":", linewidth=1.4, alpha=0.8,
            label=f"Shallowest line: G = {g_shall:.2f} s²/kg")

    # Line of Best Fit (solid blue)
    ax.plot(x_line, y_best, color=BLUE, linestyle="-", linewidth=2.3,
            label=f"Best-fit line: G = {g_best:.3f} s²/kg, c = {c_best:.3f} s²")

    # Steepest Worst Acceptable Line (dashed red)
    ax.plot(x_line, y_steep, color=RED, linestyle="--", linewidth=2.0,
            label=f"Worst acceptable line: G = {g_steep:.3f} s²/kg, c = {c_steep:.3f} s²")

    # Large gradient triangle on LOBF (from m = 0.10 to m = 0.60, spanning > 50% of drawn line)
    tx1, tx2 = 0.10, 0.60
    ty1, ty2 = g_best * tx1 + c_best, g_best * tx2 + c_best
    ax.plot([tx1, tx2, tx2], [ty1, ty1, ty2], color=GREEN, linestyle="-.", linewidth=1.5, alpha=0.85)
    ax.text(0.35, ty1 - 0.055, "Δm = 0.500 kg  (> half the line)", ha="center", va="top", fontsize=9.2, color=GREY)
    ax.text(0.612, 0.5 * (ty1 + ty2) - 0.03, f"Δ(T²) = {ty2 - ty1:.3f} s²", ha="left", va="center", fontsize=9.2, color=GREY)

    # Data points + vertical error bars
    ax.errorbar(
        M, T2, yerr=DT2,
        fmt="x", markersize=6.5, markeredgewidth=1.8,
        color=PURPLE, ecolor=PURPLE, elinewidth=1.6, capsize=4.5, capthick=1.5,
        zorder=5, label="Measured points with ±Δ(T²) error bars",
    )

    # Highlight the two pinning endpoints of the steepest WAL
    ax.scatter([M[i_s], M[j_s]], [yi_s, yj_s], s=58, facecolors="none", edgecolors=RED, linewidths=1.8, zorder=6)
    ax.annotate(
        f"Bottom of bar {i_s + 1}\n({M[i_s]:.2f}, {yi_s:.3f})",
        xy=(M[i_s], yi_s), xytext=(0.145, 0.10),
        fontsize=8.8, color=GREY,
        arrowprops=dict(arrowstyle="->", color=RED, lw=1.2, shrinkA=2, shrinkB=4),
    )
    ax.annotate(
        f"Top of bar {j_s + 1}\n({M[j_s]:.2f}, {yj_s:.3f})",
        xy=(M[j_s], yj_s), xytext=(0.47, 1.24), ha="center",
        fontsize=8.8, color=GREY,
        arrowprops=dict(arrowstyle="->", color=RED, lw=1.2, shrinkA=2, shrinkB=4),
    )

    # Intercept bracket at m = 0
    ax.scatter([0.0, 0.0], [c_best, c_steep], s=32, color=[BLUE, RED], zorder=6)
    ax.annotate(
        f"c (best) = {c_best:.3f} s²\nc (worst) = {c_steep:.4f} s²\nΔc = ±{dc_p5:.3f} s²",
        xy=(0.004, 0.5 * (c_best + c_steep)), xytext=(0.055, 0.52),
        fontsize=8.8, color=GREY,
        arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.1, shrinkA=2, shrinkB=4),
    )

    ax.set_xlim(-0.02, 0.72)
    ax.set_ylim(0.0, 1.38)
    ax.set_xlabel("Added mass, m / kg", fontsize=11, labelpad=6)
    ax.set_ylabel("Squared period, T² / s²", fontsize=11, labelpad=6)
    ax.set_title("9702 Paper 5: Error Bars, Best-Fit Line & Worst Acceptable Line", fontsize=12, pad=10)

    # Clean spines
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    leg = ax.legend(loc="upper left", frameon=True, framealpha=0.0, edgecolor=GREY, fontsize=8.8)
    for txt in leg.get_texts():
        txt.set_color(GREY)

    save_svg(fig, "recording-paper5-wal.svg")


if __name__ == "__main__":
    main()
