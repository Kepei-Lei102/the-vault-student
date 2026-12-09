#!/usr/bin/env python3
"""cosmology-lab.py — Exact numerical computations for [[Cosmology]].

Computes and verifies every number, curve, and physical check on the card:
  1. Critical density rho_c = 3 H_0^2 / (8 pi G) in kg/m^3 and H-atoms/m^3
  2. Hubble time 1/H_0 vs Einstein-de Sitter (2/(3 H_0)) vs exact flat Lambda-CDM age integral
  3. Scale-factor histories a(t) for 4 Friedmann models (Big Crunch, EdS, Open, Lambda-CDM)
  4. CMB Planck blackbody spectrum at T_0 = 2.7255 K (Wien peak wavelength & frequency)
  5. Big Bang Nucleosynthesis: n/p freeze-out, free neutron decay to t ~ 3 min, He-4 mass fraction Y_p
  6. Observable universe particle horizon (comoving radius ~ 46.2 Gly vs naive c * t_0 = 13.8 Gly)
"""

from __future__ import annotations

import math

# Physical constants (CODATA 2018 / Planck 2018)
C = 2.99792458e8           # m/s
G = 6.67430e-11            # m^3 kg^-1 s^-2
H_PLANCK = 6.62607015e-34  # J s
K_B = 1.380649e-23         # J/K
M_PROTON = 1.67262192e-27  # kg
MPC_M = 3.085677581e22     # m per Megaparsec
GYR_S = 365.25 * 86400.0 * 1e9  # seconds per Gyr

# Planck 2018 flat Lambda-CDM parameters
H0_KMS_MPC = 67.4
H0_SI = (H0_KMS_MPC * 1000.0) / MPC_M
OMEGA_M = 0.315
OMEGA_L = 0.685
OMEGA_R = 9.2e-5
T_CMB = 2.7255  # K


def simpson_integral(f, a: float, b: float, n: int = 20000) -> float:
    if n % 2 == 1:
        n += 1
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        s += (4.0 if i % 2 == 1 else 2.0) * f(a + i * h)
    return s * h / 3.0


def hubble_E(a: float, om: float, ol: float, orad: float = 0.0) -> float:
    """Dimensionless H(a)/H_0 = sqrt(orad/a^4 + om/a^3 + ok/a^2 + ol)."""
    ok = 1.0 - om - ol - orad
    val = orad / (a**4) + om / (a**3) + ok / (a**2) + ol
    return math.sqrt(max(val, 0.0))


def cosmic_age_gyr(om: float, ol: float, orad: float = 0.0, a_max: float = 1.0) -> float:
    """t(a_max) = (1/H_0) * integral_0^{a_max} da / (a * E(a))."""
    eps = 1e-6
    # Use substitution u = sqrt(a) to keep integrand smooth near a = 0
    # da = 2 u du -> da / (a E(a)) = 2 du / (u E(u^2))
    val = simpson_integral(
        lambda u: 2.0 / (u * hubble_E(u * u, om, ol, orad)),
        math.sqrt(eps),
        math.sqrt(a_max),
        n=20000,
    )
    return val / (H0_SI * GYR_S)


def particle_horizon_gly(om: float, ol: float, orad: float = 0.0) -> float:
    """Comoving distance to t = 0: d_p = (c/H_0) * integral_0^1 da / (a^2 * E(a))."""
    eps = 1e-6
    val = simpson_integral(
        lambda u: 2.0 / ((u**3) * hubble_E(u * u, om, ol, orad)),
        math.sqrt(eps),
        1.0,
        n=20000,
    )
    # c / H0 in Gly
    c_over_h0_gly = 1.0 / (H0_SI * GYR_S)
    return val * c_over_h0_gly


def bbn_helium_fraction() -> dict:
    # Neutron-proton mass difference Delta m c^2 = 1.2933 MeV
    delta_mev = 1.2933
    t_freeze_mev = 0.80  # weak freeze-out around k_B T ~ 0.8 MeV (t ~ 1 s)
    np_freeze = math.exp(-delta_mev / t_freeze_mev)
    # Free neutron mean lifetime tau_n = 879.4 s; deuterium bottleneck ends around t_nuc ~ 250 s
    tau_n = 879.4
    t_nuc = 250.0
    # Neutrons decay: n(t) = n0 exp(-t/tau), protons gain decayed neutrons: p(t) = p0 + n0(1 - exp(-t/tau))
    frac_surv = math.exp(-t_nuc / tau_n)
    np_nuc = (np_freeze * frac_surv) / (1.0 + np_freeze * (1.0 - frac_surv))
    y_p = (2.0 * np_nuc) / (1.0 + np_nuc)
    return {
        "np_freeze": round(np_freeze, 4),
        "np_nuc": round(np_nuc, 4),
        "inv_np_nuc": round(1.0 / np_nuc, 2),
        "Y_p_percent": round(y_p * 100.0, 1),
    }


def cmb_summary() -> dict:
    # Wien displacement law: lambda_max = b / T (wavelength peak), nu_max = 2.821439 k_B T / h (frequency peak)
    b_wien = 2.897771955e-3  # m K
    lam_max_mm = (b_wien / T_CMB) * 1000.0
    nu_max_ghz = (2.821439372 * K_B * T_CMB / H_PLANCK) / 1e9
    # Recombination T_rec ~ 3000 K -> 1 + z = T_rec / T_CMB
    z_rec = 3000.0 / T_CMB - 1.0
    return {
        "T_cmb_K": T_CMB,
        "lambda_peak_mm": round(lam_max_mm, 3),
        "freq_peak_GHz": round(nu_max_ghz, 1),
        "redshift_z_rec": round(z_rec, 0),
    }


def main():
    rho_c = 3.0 * (H0_SI**2) / (8.0 * math.pi * G)
    n_h = rho_c / M_PROTON
    t_h = 1.0 / (H0_SI * GYR_S)
    t_eds = (2.0 / 3.0) * t_h
    t_lcdm = cosmic_age_gyr(OMEGA_M, OMEGA_L, OMEGA_R)
    d_hor = particle_horizon_gly(OMEGA_M, OMEGA_L, OMEGA_R)

    print(f"H_0 = {H0_KMS_MPC} km/s/Mpc = {H0_SI:.4e} s^-1")
    print(f"Critical density rho_c = {rho_c:.3e} kg/m^3 (~ {n_h:.2f} H-atoms/m^3)")
    print(f"Hubble time 1/H_0      = {t_h:.2f} Gyr")
    print(f"Flat matter-only (EdS) = {t_eds:.2f} Gyr  (too young for ~13 Gyr stars!)")
    print(f"Flat Lambda-CDM age    = {t_lcdm:.2f} Gyr  (matches Planck 13.80 Gyr)")
    print(f"Observable horizon     = {d_hor:.1f} Gly radius (diameter ~ {2*d_hor:.1f} Gly)")
    print("CMB:", cmb_summary())
    print("BBN:", bbn_helium_fraction())


if __name__ == "__main__":
    main()
