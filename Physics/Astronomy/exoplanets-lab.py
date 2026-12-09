#!/usr/bin/env python3
"""Exoplanets numerical lab & SVG generator.

Computes verified physical quantities for the Exoplanets deep card:
  1. Barycentre offset and radial-velocity semi-amplitude K
  2. Transit depth (Rp/R*)^2, geometric transit probability R*/a, and duration
  3. Bulk density from combined RV mass + transit radius
  4. Direct-imaging angular separation, Rayleigh limit, and visible vs IR contrast
  5. Generates two dual-theme Vault SVGs:
       - exoplanets-rv-and-transit.svg
       - exoplanets-mass-radius-map.svg
"""

import math
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ── Physical constants (IAU / CODATA) ────────────────────────────────────────
G = 6.67430e-11          # m^3 kg^-1 s^-2
C = 2.99792458e8         # m s^-1
AU = 1.495978707e11      # m
PC = 3.085677581e16      # m
DAY = 86400.0            # s
YEAR = 365.25 * DAY      # s

M_SUN = 1.98847e30       # kg
R_SUN = 6.957e8          # m
M_JUP = 1.89813e27       # kg
R_JUP = 6.9911e7         # m (volumetric mean)
M_EARTH = 5.9722e24      # kg
R_EARTH = 6.371e6        # m

# Vault semantic palette (dual-theme: #888 text, transparent background)
BLUE = "#2563eb"
PURPLE = "#7c3aed"
GREEN = "#059669"
RED = "#dc2626"
AMBER = "#f59e0b"
CYAN = "#0891b2"
GREY = "#888888"


def rv_semi_amplitude(m_planet: float, m_star: float, period_s: float, inc_deg: float = 90.0, ecc: float = 0.0) -> float:
    """Radial-velocity semi-amplitude K (m/s) for a planet orbiting a star."""
    sin_i = math.sin(math.radians(inc_deg))
    prefactor = (2.0 * math.pi * G / period_s) ** (1.0 / 3.0)
    return prefactor * (m_planet * sin_i) / ((m_star + m_planet) ** (2.0 / 3.0)) / math.sqrt(1.0 - ecc ** 2)


def semi_major_axis(m_star: float, m_planet: float, period_s: float) -> float:
    """Kepler's third law: semi-major axis a (m)."""
    return (G * (m_star + m_planet) * period_s ** 2 / (4.0 * math.pi ** 2)) ** (1.0 / 3.0)


def barycentre_offset(a_m: float, m_planet: float, m_star: float) -> float:
    """Distance of the star's centre from the system barycentre (m)."""
    return a_m * m_planet / (m_star + m_planet)


def transit_depth(r_planet: float, r_star: float) -> float:
    """Fractional flux drop (Rp / R*)^2 during full transit (neglecting limb darkening)."""
    return (r_planet / r_star) ** 2


def transit_duration_central(period_s: float, r_star: float, r_planet: float, a_m: float) -> float:
    """Total transit duration T14 (s) for a central (b = 0) circular transit."""
    return (period_s / math.pi) * math.asin((r_star + r_planet) / a_m)


def bulk_density_g_cm3(mass_kg: float, radius_m: float) -> float:
    """Mean bulk density in g/cm^3."""
    vol = (4.0 / 3.0) * math.pi * radius_m ** 3
    return (mass_kg / vol) / 1000.0


def verify_numbers() -> None:
    print("=== 1. BARYCENTRE & RADIAL VELOCITY ===")
    systems = [
        ("51 Pegasi b (Hot Jupiter, sin i = 1)", 0.468 * M_JUP, 1.11 * M_SUN, 4.230785 * DAY, 90.0),
        ("HD 209458 b (i = 86.7 deg)",           0.685 * M_JUP, 1.119 * M_SUN, 3.5247486 * DAY, 86.71),
        ("Jupiter around Sun",                   1.0 * M_JUP,   1.0 * M_SUN,  11.862 * YEAR, 90.0),
        ("Earth around Sun",                     1.0 * M_EARTH, 1.0 * M_SUN,  1.0 * YEAR, 90.0),
        ("Proxima Centauri b (M-dwarf, sin i=1)", 1.07 * M_EARTH, 0.1221 * M_SUN, 11.186 * DAY, 90.0),
    ]
    for name, mp, ms, P, inc in systems:
        a = semi_major_axis(ms, mp, P)
        r_star = barycentre_offset(a, mp, ms)
        K = rv_semi_amplitude(mp, ms, P, inc)
        dl_over_l = K / C
        print(
            f"  {name:38s}: a={a/AU:6.4f} AU | r*={r_star/1e3:9.1f} km ({r_star/R_SUN:5.3f} R_sun) "
            f"| K={K:6.2f} m/s | dlam/lam={dl_over_l:.2e}"
        )

    print("\n=== 2. TRANSIT PHOTOMETRY ===")
    transits = [
        ("HD 209458 b (Hot Jupiter)", 1.359 * R_JUP, 1.155 * R_SUN, 0.04707 * AU, 3.5247486 * DAY),
        ("Jupiter across Sun",        1.0 * R_JUP,   1.0 * R_SUN,   5.204 * AU,   11.862 * YEAR),
        ("Earth across Sun",          1.0 * R_EARTH, 1.0 * R_SUN,   1.0 * AU,     1.0 * YEAR),
        ("TRAPPIST-1 e (M8V dwarf)",  0.920 * R_EARTH, 0.1192 * R_SUN, 0.02925 * AU, 6.101 * DAY),
    ]
    for name, rp, rs, a, P in transits:
        d = transit_depth(rp, rs)
        prob = (rs + rp) / a
        t14_hr = transit_duration_central(P, rs, rp, a) / 3600.0
        print(
            f"  {name:28s}: depth={d*100:6.4f}% ({d*1e6:7.0f} ppm) "
            f"| P_tr={prob*100:5.2f}% | T14(b=0)={t14_hr:5.2f} hr"
        )

    print("\n=== 3. BULK DENSITIES (MASS + RADIUS) ===")
    worlds = [
        ("Earth",          1.0 * M_EARTH,    1.0 * R_EARTH),
        ("TRAPPIST-1 e",   0.692 * M_EARTH,  0.920 * R_EARTH),
        ("GJ 1214 b",      8.17 * M_EARTH,   2.742 * R_EARTH),
        ("Neptune",        17.15 * M_EARTH,  3.865 * R_EARTH),
        ("Jupiter",        317.8 * M_EARTH,  10.97 * R_EARTH),
        ("Saturn",         95.16 * M_EARTH,  9.14 * R_EARTH),
        ("HD 209458 b",    217.7 * M_EARTH,  14.91 * R_EARTH),
    ]
    for name, m, r in worlds:
        print(f"  {name:16s}: M={m/M_EARTH:6.2f} M_E | R={r/R_EARTH:5.2f} R_E | rho={bulk_density_g_cm3(m, r):.2f} g/cm^3")

    print("\n=== 4. DIRECT IMAGING RESOLUTION & CONTRAST ===")
    # HR 8799 b: ~68 AU at 40.9 pc; Earth at 10 pc = 0.1 arcsec
    for label, a_au, d_pc in [("Earth-twin at 10 pc", 1.0, 10.0), ("Jupiter-twin at 10 pc", 5.2, 10.0), ("HR 8799 b (68 AU at 40.9 pc)", 68.0, 40.9)]:
        theta_arcsec = a_au / d_pc
        theta_rad = math.radians(theta_arcsec / 3600.0)
        d_vis = 1.22 * 550e-9 / theta_rad
        d_ir = 1.22 * 2.2e-6 / theta_rad
        print(f"  {label:30s}: sep={theta_arcsec:5.3f}\" | min D (550nm)={d_vis:5.2f} m | min D (2.2um)={d_ir:5.2f} m")
    # Reflected visible contrast of Earth: A_g * (Rp / a)^2 ~ 0.3 * (6.37e6 / 1.5e11)^2
    c_earth_vis = 0.30 * (R_EARTH / AU) ** 2
    # Thermal IR contrast of young hot giant (1000 K, 1.2 R_J) vs Sun-like star (5800 K, 1 R_sun) in Rayleigh-Jeans limit:
    # (Rp/R*)^2 * (Tp/T*)
    c_young_ir = (1.2 * R_JUP / R_SUN) ** 2 * (1000.0 / 5800.0)
    print(f"  Earth reflected visible contrast ~ {c_earth_vis:.2e} (~1e-10)")
    print(f"  Young 1000 K giant IR (RJ limit) ~ {c_young_ir:.2e} (~2.5e-3 in far-IR; ~1e-5–1e-6 in near-IR)")


def style_axes(ax):
    ax.set_facecolor("none")
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("bottom", "left"):
        ax.spines[sp].set_color(GREY)
        ax.spines[sp].set_linewidth(1.1)
    ax.tick_params(colors=GREY, labelsize=9.5)
    ax.xaxis.label.set_color(GREY)
    ax.yaxis.label.set_color(GREY)
    ax.title.set_color(GREY)
    ax.grid(True, color=GREY, alpha=0.18, linestyle="--", linewidth=0.7)


def make_rv_and_transit_svg(out_path: Path) -> None:
    plt.rcParams["svg.fonttype"] = "none"
    plt.rcParams["font.sans-serif"] = ["Helvetica Neue", "DejaVu Sans", "Arial"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.6), dpi=150)
    fig.patch.set_alpha(0.0)
    fig.subplots_adjust(left=0.075, right=0.975, top=0.84, bottom=0.16, wspace=0.27)

    # ── Panel A: Radial-velocity wobble of 51 Pegasi ─────────────────────────
    style_axes(ax1)
    P_peg = 4.230785
    K_peg = rv_semi_amplitude(0.468 * M_JUP, 1.11 * M_SUN, P_peg * DAY)  # ~55.9 m/s
    t = np.linspace(0, 2.0 * P_peg, 600)
    vr = K_peg * np.sin(2.0 * np.pi * t / P_peg)

    ax1.axhline(0, color=GREY, lw=1.0, alpha=0.55)
    # Fill redshift (>0) and blueshift (<0) lobes cleanly
    ax1.fill_between(t, 0, vr, where=(vr >= 0), color=RED, alpha=0.14, interpolate=True)
    ax1.fill_between(t, 0, vr, where=(vr <= 0), color=BLUE, alpha=0.14, interpolate=True)
    ax1.plot(t, vr, color=BLUE, lw=2.3, label=f"51 Pegasi b (K = {K_peg:.1f} m/s, P = 4.23 d)")

    # Synthetic measurement points (reproducible)
    rng = np.random.default_rng(1995)
    t_obs = np.linspace(0.25, 2.0 * P_peg - 0.2, 18)
    v_obs = K_peg * np.sin(2.0 * np.pi * t_obs / P_peg) + rng.normal(0, 3.2, size=t_obs.size)
    ax1.errorbar(t_obs, v_obs, yerr=3.5, fmt="o", ms=4.2, color=PURPLE, ecolor=PURPLE, elinewidth=1.0, capsize=2, alpha=0.88, zorder=5)

    # Reference Jupiter-on-Sun amplitude
    K_jup = rv_semi_amplitude(M_JUP, M_SUN, 11.862 * YEAR)
    ax1.axhline(K_jup, color=AMBER, ls=":", lw=1.5, alpha=0.9)
    ax1.text(8.35, K_jup + 3.2, f"Jupiter on Sun ({K_jup:.1f} m/s)", color=GREY, fontsize=8.4, ha="right")

    # Double-headed amplitude marker at first crest
    t_crest = P_peg / 4.0
    ax1.annotate("", xy=(t_crest, K_peg), xytext=(t_crest, 0),
                 arrowprops=dict(arrowstyle="<->", color=RED, lw=1.4))
    ax1.plot([t_crest, 2.35], [K_peg, K_peg], color=RED, ls=":", lw=0.9, alpha=0.6)
    ax1.text(2.42, 42.0, f"+K = {K_peg:.0f} m/s\n(receding / red)", color=GREY, fontsize=8.4, va="center", ha="left")

    t_trough = 3.0 * P_peg / 4.0
    ax1.text(t_trough, -K_peg - 11.5, "approaching / blue", color=GREY, fontsize=8.4, ha="center")

    # Period bracket between two peaks
    ax1.annotate("", xy=(t_crest + P_peg, K_peg + 8), xytext=(t_crest, K_peg + 8),
                 arrowprops=dict(arrowstyle="<->", color=GREEN, lw=1.4))
    ax1.text(t_crest + P_peg * 0.5, K_peg + 11.5, "P = 4.23 days", color=GREY, fontsize=8.6, ha="center", fontweight="bold")

    ax1.set_xlim(0, 2.0 * P_peg)
    ax1.set_ylim(-76, 82)
    ax1.set_xlabel("Time (days)", fontsize=10)
    ax1.set_ylabel("Star radial velocity, v_r (m/s)", fontsize=10)
    ax1.set_title("A. Radial-Velocity Wobble (51 Pegasi)", fontsize=11, fontweight="bold", pad=10)

    # ── Panel B: Transit light curve of HD 209458 b ──────────────────────────
    style_axes(ax2)
    # Exact geometric circle-overlap transit model (uniform disk)
    rp_over_rs = (1.359 * R_JUP) / (1.155 * R_SUN)  # 0.1182 -> depth 1.40%
    depth = rp_over_rs ** 2
    b = 0.51  # real impact parameter of HD 209458 b (~0.51 for i=86.71 deg)
    # Total duration ~3.07 hours (half-duration 1.535 hr)
    t_hr = np.linspace(-2.6, 2.6, 800)
    # Projected centre-to-centre separation z(t) in units of R_star
    # At t1/t4, z = 1 + k; at t=0, z = b. So x_orb(t) = sqrt((1+k)^2 - b^2) * (t / t_half)
    k = rp_over_rs
    t_half = 1.535  # hr
    x_max = math.sqrt((1.0 + k) ** 2 - b ** 2)
    z = np.sqrt(b ** 2 + (x_max * (t_hr / t_half)) ** 2)

    flux = np.ones_like(t_hr)
    for idx, zi in enumerate(z):
        if zi >= 1.0 + k:
            overlap = 0.0
        elif zi <= 1.0 - k:
            overlap = math.pi * k * k
        else:
            # Circle-circle intersection area for radii 1 and k separated by zi
            c1 = max(-1.0, min(1.0, (zi * zi + k * k - 1.0) / (2.0 * zi * k)))
            c2 = max(-1.0, min(1.0, (zi * zi + 1.0 - k * k) / (2.0 * zi)))
            t1 = k * k * math.acos(c1)
            t2 = math.acos(c2)
            t3 = 0.5 * math.sqrt(max(0.0, (-zi + k + 1.0) * (zi + k - 1.0) * (zi - k + 1.0) * (zi + k + 1.0)))
            overlap = t1 + t2 - t3
        flux[idx] = 1.0 - overlap / math.pi

    # Slight realistic limb darkening softens the bottom slightly (u=0.35 linear approximation)
    # Keep uniform-disk exact flat bottom so textbook (Rp/R*)^2 depth reads cleanly!
    flux_pct = (flux - 1.0) * 100.0  # in percent change (0 to -1.40%)

    ax2.axhline(0.0, color=GREY, lw=1.0, alpha=0.55)
    ax2.fill_between(t_hr, 0.0, flux_pct, color=CYAN, alpha=0.16)
    ax2.plot(t_hr, flux_pct, color=CYAN, lw=2.5)

    # Photometric points
    t_p = np.linspace(-2.45, 2.45, 34)
    f_p = np.interp(t_p, t_hr, flux_pct) + rng.normal(0, 0.045, size=t_p.size)
    ax2.scatter(t_p, f_p, s=16, color=BLUE, alpha=0.72, zorder=4)

    # Contact points t1, t2, t3, t4
    t_in = t_half * math.sqrt((1.0 - k) ** 2 - b ** 2) / x_max
    for tx, lbl in [(-t_half, "t1"), (-t_in, "t2"), (t_in, "t3"), (t_half, "t4")]:
        ax2.axvline(tx, color=GREY, ls=":", lw=0.95, alpha=0.65)
        ax2.text(tx, 0.16, lbl, color=GREY, fontsize=8.5, ha="center", fontweight="bold")

    # Depth arrow (shifted left of centre so label sits cleanly inside flat bottom)
    ax2.annotate("", xy=(-0.42, -depth * 100.0), xytext=(-0.42, 0.0),
                 arrowprops=dict(arrowstyle="<->", color=RED, lw=1.5))
    ax2.text(-0.28, -depth * 50.0, f"Depth = (Rp / R*)^2\n= {depth*100:.2f}%", color=GREY, fontsize=8.4, va="center")

    # Duration bracket
    ax2.annotate("", xy=(t_half, -1.68), xytext=(-t_half, -1.68),
                 arrowprops=dict(arrowstyle="<->", color=GREEN, lw=1.4))
    ax2.text(0.0, -1.85, "Transit duration T14 = 3.1 hr  (sets inclination & orbit)", color=GREY, fontsize=8.3, ha="center")

    # Earth-across-Sun scale note
    ax2.text(-2.45, -1.28, "Earth across Sun:\n0.0084% (84 ppm)", color=GREY, fontsize=8.1, ha="left",
             bbox=dict(boxstyle="round,pad=0.28", facecolor="none", edgecolor=AMBER, lw=1.0))

    ax2.set_xlim(-2.6, 2.6)
    ax2.set_ylim(-1.98, 0.34)
    ax2.set_xlabel("Time from mid-transit (hours)", fontsize=10)
    ax2.set_ylabel("Relative brightness change (%)", fontsize=10)
    ax2.set_title("B. Transit Light Curve (HD 209458 b)", fontsize=11, fontweight="bold", pad=10)

    fig.suptitle("Two Indirect Signatures of an Unseen Planet", color=GREY, fontsize=12.5, fontweight="bold", y=0.96)
    fig.savefig(out_path, format="svg", transparent=True)
    plt.close(fig)
    postprocess_svg(out_path)


def make_mass_radius_svg(out_path: Path) -> None:
    plt.rcParams["svg.fonttype"] = "none"
    plt.rcParams["font.sans-serif"] = ["Helvetica Neue", "DejaVu Sans", "Arial"]

    fig, ax = plt.subplots(figsize=(9.6, 5.4), dpi=150)
    fig.patch.set_alpha(0.0)
    fig.subplots_adjust(left=0.095, right=0.96, top=0.87, bottom=0.14)
    style_axes(ax)

    # Constant bulk-density reference lines: M = (4/3) pi R^3 rho  =>  R/R_E = ((M/M_E) * (rho_E / rho))^(1/3)
    rho_earth = 5.514  # g/cm^3
    m_grid = np.logspace(-1.2, 3.05, 300)
    density_curves = [
        (8.0,  "Pure iron (8.0 g/cm3)",   RED,    ":",  140.0, 0.78),
        (5.51, "Rocky / Earth-like (5.5)", AMBER,  "--", 42.0, 1.11),
        (1.5,  "Water / ice world (1.5)",  CYAN,   "--", 26.0, 1.11),
        (0.5,  "Puffy gas giant (0.5)",    PURPLE, ":",  1.15, 1.12),
    ]
    for rho, lbl, col, ls, m_txt, y_mult in density_curves:
        r_grid = (m_grid * (rho_earth / rho)) ** (1.0 / 3.0)
        ax.plot(m_grid, r_grid, color=col, ls=ls, lw=1.4, alpha=0.72)
        r_txt = (m_txt * (rho_earth / rho)) ** (1.0 / 3.0)
        va = "bottom" if y_mult >= 1.0 else "top"
        ax.text(m_txt, r_txt * y_mult, lbl, color=GREY, fontsize=8.2, rotation=16.0, ha="left", va=va)

    # Shaded Fulton Radius Valley (1.5 - 2.0 R_Earth)
    ax.axhspan(1.5, 2.0, color=AMBER, alpha=0.12)
    ax.text(22.0, 1.72, "Radius Valley (1.5-2.0 R_E): photoevaporation strips thin H/He", color=GREY, fontsize=8.2, va="center", ha="left")

    # Real benchmark worlds (mass in M_Earth, radius in R_Earth, color, dx_mult, dy_mult, ha)
    worlds = [
        ("Mars",         0.107,  0.532, AMBER,  1.18, 0.96, "left"),
        ("Venus",        0.815,  0.949, AMBER,  0.84, 0.78, "right"),
        ("Earth",        1.00,   1.00,  GREEN,  1.14, 1.24, "left"),
        ("TRAPPIST-1 e", 0.692,  0.920, GREEN,  0.82, 1.24, "right"),
        ("Kepler-10 b",  3.26,   1.47,  RED,    1.18, 0.88, "left"),
        ("GJ 1214 b",    8.17,   2.74,  CYAN,   0.82, 1.18, "right"),
        ("Neptune",      17.15,  3.86,  BLUE,   1.20, 0.88, "left"),
        ("Saturn",       95.16,  9.14,  PURPLE, 0.82, 1.08, "right"),
        ("Jupiter",      317.8,  10.97, BLUE,   1.18, 0.86, "left"),
        ("HD 209458 b\n(inflated Hot Jupiter)", 217.7, 14.91, RED, 0.80, 1.10, "right"),
    ]
    for name, m, r, col, dx, dy, ha in worlds:
        marker = "s" if name in ("Earth", "Jupiter", "Neptune", "Saturn", "Venus", "Mars") else "o"
        size = 64 if name in ("Earth", "HD 209458 b\n(inflated Hot Jupiter)", "TRAPPIST-1 e") else 46
        ax.scatter([m], [r], s=size, color=col, marker=marker, edgecolors="#ffffff", linewidths=0.9, zorder=6)
        ax.text(m * dx, r * dy, name, color=GREY, fontsize=8.6, ha=ha, va="center",
                fontweight="bold" if name in ("Earth", "HD 209458 b\n(inflated Hot Jupiter)", "TRAPPIST-1 e") else "normal")

    # Region labels
    ax.text(4.8, 0.72, "Rocky Worlds\n(Fe + silicate)", color=GREY, fontsize=9.0, fontweight="bold", ha="center",
            bbox=dict(boxstyle="round,pad=0.3", facecolor="none", edgecolor=GREEN, lw=1.0))
    ax.text(5.2, 7.6, "Sub-Neptunes /\nIce Giants", color=GREY, fontsize=9.0, fontweight="bold", ha="center",
            bbox=dict(boxstyle="round,pad=0.3", facecolor="none", edgecolor=CYAN, lw=1.0))
    ax.text(210.0, 26.5, "Gas Giants (degeneracy caps R ~ 1 R_J unless irradiated)", color=GREY, fontsize=8.4, fontweight="bold", ha="center",
            bbox=dict(boxstyle="round,pad=0.3", facecolor="none", edgecolor=PURPLE, lw=1.0))

    # Legend note for square vs circle
    ax.text(0.11, 27.5, "Squares = Solar System   |   Circles = Exoplanets", color=GREY, fontsize=8.6, fontweight="bold")

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(0.08, 1200)
    ax.set_ylim(0.45, 38)
    ax.set_xlabel("Planet Mass (Earth masses, M_E) — from Radial Velocity", fontsize=10)
    ax.set_ylabel("Planet Radius (Earth radii, R_E) — from Transit Depth", fontsize=10)
    ax.set_title("Combining RV Mass and Transit Radius Reveals What an Exoplanet Is Made Of", fontsize=11.5, fontweight="bold", pad=12)

    fig.savefig(out_path, format="svg", transparent=True)
    plt.close(fig)
    postprocess_svg(out_path)


def postprocess_svg(path: Path) -> None:
    """Apply Vault SVG conventions: width='100%', no height attribute, clean #888 text."""
    import re
    txt = path.read_text(encoding="utf-8")
    # Replace fixed width/height on root <svg> with width="100%" preserving viewBox
    txt = re.sub(
        r'(<svg\b[^>]*?)\s+width="[^"]*"\s+height="[^"]*"',
        r'\1 width="100%"',
        txt,
        count=1,
    )
    txt = re.sub(
        r'(<svg\b[^>]*?)\s+height="[^"]*"',
        r'\1',
        txt,
        count=1,
    )
    # Remove any opaque white background patch rect matplotlib may insert
    txt = re.sub(r'<g id="patch_1">.*?</g>', '', txt, flags=re.S)
    path.write_text(txt, encoding="utf-8")


if __name__ == "__main__":
    verify_numbers()
    here = Path(__file__).resolve().parent
    make_rv_and_transit_svg(here / "exoplanets-rv-and-transit.svg")
    make_mass_radius_svg(here / "exoplanets-mass-radius-map.svg")
    print("\nGenerated SVGs:")
    print(" ", here / "exoplanets-rv-and-transit.svg")
    print(" ", here / "exoplanets-mass-radius-map.svg")
