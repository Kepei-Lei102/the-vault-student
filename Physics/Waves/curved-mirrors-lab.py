#!/usr/bin/env python3
"""Curved Mirrors numerical lab & dual-theme SVG generator.

Verifies every physical quantity for the Curved Mirrors deep card:
  1. Exact reflection off a spherical mirror vs a parabolic mirror (spherical aberration)
  2. Mirror equation 1/f = 1/u + 1/v and magnification m = -v/u across all regimes
  3. Worked-example numerical checks (dentist's mirror, convex side mirror, Newtonian reflector)
  4. Generates two dual-theme Vault SVGs:
       - curved-mirrors-ray-diagrams.svg
       - curved-mirrors-sphere-vs-parabola.svg
"""

import math
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

# Vault semantic palette (dual-theme: #888 text, transparent background)
BLUE = "#2563eb"
PURPLE = "#7c3aed"
GREEN = "#059669"
RED = "#dc2626"
AMBER = "#f59e0b"
CYAN = "#0891b2"
GREY = "#888888"


def mirror_image(u: float, f: float):
    """Return (v, m) under real-is-positive sign convention (u>0 real object, f>0 concave, f<0 convex)."""
    if abs(u - f) < 1e-12:
        return math.inf, math.inf
    v = (f * u) / (u - f)
    m = -v / u
    return v, m


def exact_sphere_focus_x(y: float, R: float) -> float:
    """For a concave spherical mirror of radius R with vertex at x=0 and centre at x=-R (opening left):
    incoming parallel ray at height y reflects and crosses the axis at x_cross (distance in front of vertex).
    Returns distance from vertex along the optical axis (positive = in front of mirror)."""
    sin_th = y / R
    cos_th = math.sqrt(1.0 - sin_th ** 2)
    # Vertex at 0, centre at R (measuring positive distance in front of mirror):
    # CF = R / (2 cos theta), so distance from vertex VF = R - CF = R * (1 - 1 / (2 cos theta))
    return R * (1.0 - 1.0 / (2.0 * cos_th))


def verify_numbers() -> None:
    print("=== 1. SPHERICAL ABERRATION (R = 20 cm, paraxial f = 10.00 cm) ===")
    R = 20.0
    for y in (1.0, 4.0, 8.0, 12.0, 15.0):
        vf = exact_sphere_focus_x(y, R)
        aberr = 10.0 - vf
        print(f"  Ray height y = {y:4.1f} cm (y/R = {y/R:.2f}): crosses axis at {vf:6.3f} cm  (misses F by {aberr:+.3f} cm)")

    print("\n=== 2. WORKED EXAMPLES ===")
    # Ex 1: Concave dentist's mirror, R = 8.0 cm -> f = +4.0 cm, tooth at u = 2.5 cm
    v1, m1 = mirror_image(2.5, 4.0)
    print(f"  Dentist's mirror (f=+4.0 cm, u=2.5 cm): v = {v1:+.2f} cm (virtual, behind mirror), m = {m1:+.2f}x")
    # Ex 2: Concave optical bench (AP Physics 2 style), f = +15 cm, object u = 25 cm
    v2, m2 = mirror_image(25.0, 15.0)
    print(f"  Concave real image (f=+15 cm, u=25 cm): v = {v2:+.2f} cm (real, in front), m = {m2:+.2f}x")
    # Ex 3: Convex car side mirror, R = -1.60 m -> f = -0.80 m, car at u = 12.0 m
    v3, m3 = mirror_image(12.0, -0.80)
    print(f"  Convex car mirror (f=-0.80 m, u=12.0 m): v = {v3:+.3f} m (virtual, behind), m = {m3:+.4f}x")
    # Ex 4: Sensitivity dv/du = -m^2 at u = 25 cm, f = 15 cm
    print(f"  Sensitivity dv/du = -m^2 = {-(m2**2):.2f} at u=25 cm")


def draw_arrow(ax, x0, y0, x1, y1, color, lw=2.4, hw=0.18, hl=0.22):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-|>,head_width=0.32,head_length=0.45", color=color, lw=lw, shrinkA=0, shrinkB=0))


def draw_ray(ax, x0, y0, x1, y1, color, lw=1.6, ls="-", arrow_frac=0.52):
    ax.plot([x0, x1], [y0, y1], color=color, lw=lw, ls=ls, zorder=3)
    if ls == "-" and arrow_frac is not None:
        xm = x0 + arrow_frac * (x1 - x0)
        ym = y0 + arrow_frac * (y1 - y0)
        dx = (x1 - x0) * 0.01
        dy = (y1 - y0) * 0.01
        ax.annotate("", xy=(xm + dx, ym + dy), xytext=(xm - dx, ym - dy),
                    arrowprops=dict(arrowstyle="-|>,head_width=0.22,head_length=0.34", color=color, lw=lw, shrinkA=0, shrinkB=0),
                    zorder=4)


def draw_mirror_arc(ax, concave=True, x_vertex=0.0, half_h=2.05):
    """Draw a clean curved mirror profile with hatching on its non-reflective back side."""
    ys = np.linspace(-half_h, half_h, 120)
    # Gentle visual curvature for clear paraxial ray geometry
    k = 0.095 if concave else -0.095
    xs = x_vertex - k * (ys ** 2)
    ax.plot(xs, ys, color=CYAN, lw=3.2, solid_capstyle="round", zorder=5)
    # Hatching on back side (always right side x > xs)
    for yh in np.linspace(-half_h + 0.12, half_h - 0.12, 16):
        xh = x_vertex - k * (yh ** 2)
        ax.plot([xh + 0.04, xh + 0.24], [yh, yh - 0.15], color=GREY, lw=0.95, alpha=0.65, zorder=2)


def make_ray_diagrams_svg(out_path: Path) -> None:
    plt.rcParams["svg.fonttype"] = "none"
    plt.rcParams["font.sans-serif"] = ["Helvetica Neue", "DejaVu Sans", "Arial"]

    fig, axes = plt.subplots(1, 3, figsize=(13.2, 4.4), dpi=150)
    fig.patch.set_alpha(0.0)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.83, bottom=0.10, wspace=0.09)

    for ax in axes:
        ax.set_facecolor("none")
        ax.set_aspect("equal")
        ax.axis("off")

    # ── Panel A: Concave, u > 2f (Real, Inverted, Diminished) ────────────────
    ax = axes[0]
    f = 1.6
    u = 4.2   # > 2f = 3.2
    v, m = mirror_image(u, f)  # v = 2.585, m = -0.615
    ho = 1.35
    hi = m * ho  # -0.831

    ax.plot([-5.0, 1.0], [0, 0], color=GREY, lw=1.0, ls="--", alpha=0.7)
    draw_mirror_arc(ax, concave=True, x_vertex=0.0, half_h=2.05)

    # Mark C, F, V
    for xp, lbl, dx in [(-2 * f, "C", 0.0), (-f, "F", 0.0), (0.0, "V", 0.18)]:
        ax.scatter([xp], [0], s=26, color=GREY, zorder=6)
        ax.text(xp + dx, -0.34, lbl, color=GREY, fontsize=9.0, ha="center", fontweight="bold")

    # Object and real image
    draw_arrow(ax, -u, 0, -u, ho, BLUE, lw=2.5)
    ax.text(-u, ho + 0.20, "Object", color=GREY, fontsize=8.8, ha="center", fontweight="bold")
    draw_arrow(ax, -v, 0, -v, hi, GREEN, lw=2.5)
    ax.text(-v, hi - 0.62, "Real Image\n(inverted)", color=GREY, fontsize=8.4, ha="center", fontweight="bold")

    # Ray 1 (parallel -> reflects through F)
    draw_ray(ax, -u, ho, 0.0, ho, RED)
    # Extend reflected ray from (0, ho) through (-f, 0) to (-v, hi) and slightly beyond
    t_ext = 1.18
    draw_ray(ax, 0.0, ho, -v * t_ext, ho + (hi - ho) * t_ext, RED, arrow_frac=0.48)

    # Ray 2 (through F -> reflects parallel)
    draw_ray(ax, -u, ho, 0.0, hi, AMBER)
    draw_ray(ax, 0.0, hi, -4.4, hi, AMBER, arrow_frac=0.55)

    # Ray 3 (to vertex V -> equal angles)
    draw_ray(ax, -u, ho, 0.0, 0.0, PURPLE, arrow_frac=0.58)
    draw_ray(ax, 0.0, 0.0, -v * 1.25, hi * 1.25, PURPLE, arrow_frac=0.45)

    ax.set_xlim(-5.1, 1.1)
    ax.set_ylim(-2.62, 2.35)
    ax.set_title("A. Concave (u > 2f): Real, Inverted, Diminished", color=GREY, fontsize=10.2, fontweight="bold", pad=8)
    ax.text(-2.0, -2.42, "Mirror equation: f > 0, v > 0  (in front of mirror)", color=GREY, fontsize=8.4, ha="center")

    # ── Panel B: Concave, 0 < u < f (Virtual, Upright, Enlarged — Dentist's Mirror) ──
    ax = axes[1]
    f = 2.0
    u = 1.15  # < f
    v, m = mirror_image(u, f)  # v = -2.706 (behind mirror, x = +2.706), m = +2.35
    ho = 0.78
    hi = m * ho  # +1.835

    ax.plot([-4.4, 3.6], [0, 0], color=GREY, lw=1.0, ls="--", alpha=0.7)
    draw_mirror_arc(ax, concave=True, x_vertex=0.0, half_h=1.95)

    for xp, lbl, dx in [(-2 * f, "C", 0.0), (-f, "F", 0.0), (0.0, "V", 0.22)]:
        ax.scatter([xp], [0], s=26, color=GREY, zorder=6)
        ax.text(xp + dx, -0.34, lbl, color=GREY, fontsize=9.0, ha="center", fontweight="bold")

    draw_arrow(ax, -u, 0, -u, ho, BLUE, lw=2.5)
    ax.text(-u, ho + 0.18, "Object", color=GREY, fontsize=8.8, ha="center", fontweight="bold")
    # Virtual image at x = -v = +2.706
    xv = -v
    ax.plot([xv, xv], [0, hi], color=GREEN, lw=2.4, ls="--", zorder=5)
    ax.annotate("", xy=(xv, hi), xytext=(xv, hi - 0.08),
                arrowprops=dict(arrowstyle="-|>,head_width=0.30,head_length=0.42", color=GREEN, lw=2.2))
    ax.text(xv, hi + 0.16, "Virtual Image\n(upright, larger)", color=GREY, fontsize=8.3, ha="center", fontweight="bold")

    # Ray 1: parallel -> reflects through F; backward dashed to (xv, hi)
    draw_ray(ax, -u, ho, 0.0, ho, RED, arrow_frac=0.55)
    # Reflected ray from (0, ho) through (-f, 0) continuing to x = -3.8
    slope1 = (0.0 - ho) / (-f - 0.0)
    draw_ray(ax, 0.0, ho, -3.6, ho + slope1 * (-3.6), RED, arrow_frac=0.45)
    ax.plot([0.0, xv], [ho, hi], color=RED, lw=1.3, ls=":", zorder=2)

    # Ray 2: to vertex V -> equal angles; backward dashed to (xv, hi)
    draw_ray(ax, -u, ho, 0.0, 0.0, PURPLE, arrow_frac=0.55)
    slope2 = ho / u  # reflected ray goes down-left with slope +ho/u -> y = (ho/u)*x for x<0 -> wait: incoming slope -ho/u, reflected slope +ho/u
    draw_ray(ax, 0.0, 0.0, -2.9, slope2 * (-2.9), PURPLE, arrow_frac=0.50)
    ax.plot([0.0, xv], [0.0, hi], color=PURPLE, lw=1.3, ls=":", zorder=2)

    # Ray 3: from F line (aimed away from F) -> hits mirror at height hi, reflects parallel
    y_hit3 = hi
    draw_ray(ax, -u, ho, 0.0, y_hit3, AMBER, arrow_frac=0.52)
    draw_ray(ax, 0.0, y_hit3, -3.8, y_hit3, AMBER, arrow_frac=0.52)
    ax.plot([0.0, xv], [y_hit3, hi], color=AMBER, lw=1.3, ls=":", zorder=2)

    ax.set_xlim(-4.5, 3.8)
    ax.set_ylim(-2.62, 2.55)
    ax.set_title("B. Concave (u < f): Dentist's Mirror (Virtual)", color=GREY, fontsize=10.2, fontweight="bold", pad=8)
    ax.text(-0.35, -2.42, "f > 0, v < 0 (behind mirror)  |  dotted = extensions", color=GREY, fontsize=8.4, ha="center")

    # ── Panel C: Convex Mirror (Always Virtual, Upright, Diminished) ─────────
    ax = axes[2]
    f = -1.8
    u = 2.6
    v, m = mirror_image(u, f)  # v = -1.064 (behind at +1.064), m = +0.409
    ho = 1.45
    hi = m * ho  # +0.593
    xv = -v      # +1.064

    ax.plot([-3.8, 4.2], [0, 0], color=GREY, lw=1.0, ls="--", alpha=0.7)
    draw_mirror_arc(ax, concave=False, x_vertex=0.0, half_h=1.95)

    for xp, lbl, dx in [(0.0, "V", -0.22), (-f, "F", 0.0), (-2 * f, "C", 0.0)]:
        ax.scatter([xp], [0], s=26, color=GREY, zorder=6)
        ax.text(xp + dx, -0.34, lbl, color=GREY, fontsize=9.0, ha="center", fontweight="bold")

    draw_arrow(ax, -u, 0, -u, ho, BLUE, lw=2.5)
    ax.text(-u, ho + 0.18, "Object", color=GREY, fontsize=8.8, ha="center", fontweight="bold")
    ax.plot([xv, xv], [0, hi], color=GREEN, lw=2.4, ls="--", zorder=5)
    ax.annotate("", xy=(xv, hi), xytext=(xv, hi - 0.06),
                arrowprops=dict(arrowstyle="-|>,head_width=0.26,head_length=0.38", color=GREEN, lw=2.1))
    ax.text(xv + 1.15, hi + 0.72, "Virtual Image\n(upright, smaller)", color=GREY, fontsize=8.2, ha="center", fontweight="bold")

    # Ray 1: parallel -> diverges as if from F (+1.8, 0)
    draw_ray(ax, -u, ho, 0.0, ho, RED, arrow_frac=0.52)
    slope1 = (ho - 0.0) / (0.0 - (-f))  # negative slope -> goes up-left as x decreases
    draw_ray(ax, 0.0, ho, -1.35, ho + slope1 * (-1.35), RED, arrow_frac=0.52)
    ax.plot([0.0, -f], [ho, 0.0], color=RED, lw=1.3, ls=":", zorder=2)

    # Ray 2: aimed at C (+3.6, 0) -> reflects straight back!
    # Line from (-u, ho) to (+3.6, 0) hits mirror x=0 at y_c
    y_c = ho * (3.6) / (3.6 + u)
    draw_ray(ax, -u, ho, 0.0, y_c, AMBER, arrow_frac=0.52)
    ax.plot([0.0, 3.6], [y_c, 0.0], color=AMBER, lw=1.3, ls=":", zorder=2)

    # Ray 3: to vertex V -> equal angles; backward dashed to (xv, hi)
    draw_ray(ax, -u, ho, 0.0, 0.0, PURPLE, arrow_frac=0.52)
    slope3 = ho / u
    draw_ray(ax, 0.0, 0.0, -3.2, slope3 * (-3.2), PURPLE, arrow_frac=0.50)
    ax.plot([0.0, xv], [0.0, hi], color=PURPLE, lw=1.3, ls=":", zorder=2)

    ax.set_xlim(-3.9, 4.3)
    ax.set_ylim(-2.62, 2.35)
    ax.set_title("C. Convex (f < 0): Wide-Angle Side Mirror", color=GREY, fontsize=10.2, fontweight="bold", pad=8)
    ax.text(0.2, -2.42, "Always virtual, upright, diminished  (0 < |v| < |f|)", color=GREY, fontsize=8.4, ha="center")

    fig.suptitle("Three Principal Rays Locate Every Curved-Mirror Image (Solid = Real Light, Dotted = Virtual Extensions)",
                 color=GREY, fontsize=11.8, fontweight="bold", y=0.96)
    fig.savefig(out_path, format="svg", transparent=True)
    plt.close(fig)
    postprocess_svg(out_path)


def make_sphere_vs_parabola_svg(out_path: Path) -> None:
    plt.rcParams["svg.fonttype"] = "none"
    plt.rcParams["font.sans-serif"] = ["Helvetica Neue", "DejaVu Sans", "Arial"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.8), dpi=150)
    fig.patch.set_alpha(0.0)
    fig.subplots_adjust(left=0.06, right=0.97, top=0.84, bottom=0.14, wspace=0.25)

    # ── Panel A: Exact Ray Reflection — Sphere (top half) vs Parabola (bottom half) ──
    ax1.set_facecolor("none")
    ax1.set_aspect("equal")
    ax1.axis("off")

    R = 2.0
    f = R / 2.0  # 1.0, focus at x = -1.0 (mirror vertex at x = 0, opening left)

    # Draw optical axis
    ax1.plot([-2.35, 0.25], [0, 0], color=GREY, lw=1.0, ls="--", alpha=0.7)
    ax1.scatter([-f], [0], s=42, color=GREEN, zorder=8)
    ax1.text(-f - 0.44, 0.16, "F (x = f)", color=GREY, fontsize=8.8, ha="center", fontweight="bold")
    ax1.scatter([-R], [0], s=26, color=GREY, zorder=7)
    ax1.text(-R, -0.22, "C (R = 2f)", color=GREY, fontsize=8.5, ha="center")

    # Top half (y >= 0): Spherical mirror (x + R)^2 + y^2 = R^2 => x = -R + sqrt(R^2 - y^2)
    y_top = np.linspace(0.0, 1.55, 200)
    x_sph = -R + np.sqrt(R ** 2 - y_top ** 2)
    ax1.plot(x_sph, y_top, color=RED, lw=3.0, zorder=6)

    # Bottom half (y <= 0): Parabolic mirror x = -y^2 / (4f)
    y_bot = np.linspace(-1.55, 0.0, 200)
    x_par = -(y_bot ** 2) / (4.0 * f)
    ax1.plot(x_par, y_bot, color=GREEN, lw=3.0, zorder=6)

    # Exact reflection of parallel rays on TOP (spherical -> aberration!)
    for y0 in (0.35, 0.72, 1.08, 1.42):
        x0 = -R + math.sqrt(R ** 2 - y0 ** 2)
        # Inward normal points toward C = (-R, 0): n = (-R - x0, -y0) / R
        nx, ny = (-R - x0) / R, -y0 / R
        # Incoming unit ray d = (+1, 0); reflected r = d - 2(d.n)n
        dn = nx
        rx, ry = 1.0 - 2.0 * dn * nx, -2.0 * dn * ny
        # Incoming ray from x = -2.25 to (x0, y0)
        ax1.plot([-2.25, x0], [y0, y0], color=RED, lw=1.25, alpha=0.65)
        # Reflected ray until it crosses y = -0.18
        t_cross = (-0.12 - y0) / ry if ry < 0 else 1.5
        ax1.plot([x0, x0 + rx * t_cross], [y0, y0 + ry * t_cross], color=RED, lw=1.35, alpha=0.85)

    # Exact reflection of parallel rays on BOTTOM (parabola -> exact focus!)
    for y0 in (-0.35, -0.72, -1.08, -1.42):
        x0 = -(y0 ** 2) / (4.0 * f)
        # Parabola x + y^2/(4f) = 0 => normal proportional to (-1, -y0/(2f))
        nx, ny = -1.0, -y0 / (2.0 * f)
        norm = math.hypot(nx, ny)
        nx, ny = nx / norm, ny / norm
        dn = nx
        rx, ry = 1.0 - 2.0 * dn * nx, -2.0 * dn * ny
        ax1.plot([-2.25, x0], [y0, y0], color=GREEN, lw=1.25, alpha=0.65)
        # Extend through exact focus (-f, 0) slightly past axis
        t_foc = (-f - x0) / rx
        t_end = t_foc * 1.15
        ax1.plot([x0, x0 + rx * t_end], [y0, y0 + ry * t_end], color=GREEN, lw=1.35, alpha=0.88)

    ax1.text(-2.22, 1.62, "SPHERICAL (top): marginal rays focus short!\n(Spherical aberration -> blurry caustic)", color=GREY, fontsize=8.4, fontweight="bold", ha="left", va="bottom",
             bbox=dict(boxstyle="round,pad=0.28", facecolor="none", edgecolor=RED, lw=1.0))
    ax1.text(-2.22, -1.66, "PARABOLIC (bottom): EVERY parallel ray\nhits exact focus F  (telescopes & dishes)", color=GREY, fontsize=8.4, fontweight="bold", ha="left", va="top",
             bbox=dict(boxstyle="round,pad=0.28", facecolor="none", edgecolor=GREEN, lw=1.0))

    ax1.set_xlim(-2.35, 0.30)
    ax1.set_ylim(-2.10, 2.05)
    ax1.set_title("A. Why Telescopes Use Parabolas, Not Spheres", color=GREY, fontsize=10.8, fontweight="bold", pad=10)

    # ── Panel B: Image distance v/f vs Object distance u/f ───────────────────
    ax2.set_facecolor("none")
    for sp in ("top", "right"):
        ax2.spines[sp].set_visible(False)
    for sp in ("bottom", "left"):
        ax2.spines[sp].set_color(GREY)
        ax2.spines[sp].set_linewidth(1.1)
    ax2.tick_params(colors=GREY, labelsize=9.2)
    ax2.xaxis.label.set_color(GREY)
    ax2.yaxis.label.set_color(GREY)
    ax2.grid(True, color=GREY, alpha=0.18, linestyle="--", linewidth=0.7)

    # Concave mirror (f = +1): v = u / (u - 1)
    u_real = np.linspace(1.18, 4.5, 400)
    v_real = u_real / (u_real - 1.0)
    u_virt = np.linspace(0.02, 0.85, 300)
    v_virt = u_virt / (u_virt - 1.0)

    # Convex mirror (f = -1, plotted against u / |f|): v = -u / (u + 1)
    u_conv = np.linspace(0.0, 4.5, 300)
    v_conv = -u_conv / (u_conv + 1.0)

    ax2.axhline(0, color=GREY, lw=1.0, alpha=0.6)
    ax2.axvline(1.0, color=AMBER, lw=1.3, ls=":", alpha=0.85)
    ax2.axhline(1.0, color=BLUE, lw=1.0, ls=":", alpha=0.55)
    ax2.axhline(-1.0, color=PURPLE, lw=1.0, ls=":", alpha=0.55)

    ax2.plot(u_real, v_real, color=BLUE, lw=2.5, label="Concave: Real image (u > f)")
    ax2.plot(u_virt, v_virt, color=RED, lw=2.5, ls="--", label="Concave: Virtual (u < f)")
    ax2.plot(u_conv, v_conv, color=PURPLE, lw=2.5, label="Convex: Always virtual")

    # Key landmark points
    ax2.scatter([2.0], [2.0], s=48, color=GREEN, zorder=6)
    ax2.text(2.12, 2.30, "(2f, 2f): 1:1 inverted", color=GREY, fontsize=8.3, ha="left")
    ax2.text(0.46, 3.85, "u = f\n(parallel rays)", color=GREY, fontsize=8.2, ha="center", va="top")
    ax2.text(3.45, 2.35, "v -> +f as u -> inf\n(telescope)", color=GREY, fontsize=8.2, ha="center")
    ax2.text(0.46, -3.55, "Dentist's\nmirror\n(v < 0)", color=GREY, fontsize=8.1, ha="center")
    ax2.text(2.95, -2.05, "Convex mirror:\ntrapped in -|f| < v < 0", color=GREY, fontsize=8.2, ha="center")

    ax2.set_xlim(0.0, 4.5)
    ax2.set_ylim(-5.2, 5.2)
    ax2.set_xlabel("Object distance, u / |f|", fontsize=10)
    ax2.set_ylabel("Image distance, v / |f|  (+ real, - virtual)", fontsize=10)
    ax2.set_title("B. Every Regime on One Hyperbola: 1/u + 1/v = 1/f", color=GREY, fontsize=10.8, fontweight="bold", pad=10)

    fig.suptitle("Exact Mirror Geometry and the Complete Image-Distance Map", color=GREY, fontsize=12.0, fontweight="bold", y=0.96)
    fig.savefig(out_path, format="svg", transparent=True)
    plt.close(fig)
    postprocess_svg(out_path)


def postprocess_svg(path: Path) -> None:
    import re
    txt = path.read_text(encoding="utf-8")
    txt = re.sub(r'(<svg\b[^>]*?)\s+width="[^"]*"\s+height="[^"]*"', r'\1 width="100%"', txt, count=1)
    txt = re.sub(r'(<svg\b[^>]*?)\s+height="[^"]*"', r'\1', txt, count=1)
    txt = re.sub(r'<g id="patch_1">.*?</g>', '', txt, flags=re.S)
    path.write_text(txt, encoding="utf-8")


if __name__ == "__main__":
    verify_numbers()
    here = Path(__file__).resolve().parent
    make_ray_diagrams_svg(here / "curved-mirrors-ray-diagrams.svg")
    make_sphere_vs_parabola_svg(here / "curved-mirrors-sphere-vs-parabola.svg")
    print("\nGenerated SVGs:")
    print(" ", here / "curved-mirrors-ray-diagrams.svg")
    print(" ", here / "curved-mirrors-sphere-vs-parabola.svg")
