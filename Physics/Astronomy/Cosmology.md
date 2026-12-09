---
chinese: 宇宙学 (yǔzhòuxué)
aliases:
  - 宇宙学
  - 现代宇宙学
prerequisites:
  - "[[Hubble's Law and the Expanding Universe]]"
  - "[[Gravitational Fields]]"
  - "[[Nuclear Physics]]"
  - "[[General Relativity]]"
  - "[[Stellar Luminosity and Size]]"
leads_to: []
tags:
  - subject/physics
  - domain/astronomy
  - domain/cosmology
  - level/A-Level
  - level/IB-HL
  - level/university
  - level/enrichment
  - type/deep
  - type/derivation
  - type/concept
  - notation/friedmann-equation
  - notation/density-parameter-omega
  - misconception/big-bang-had-a-spatial-centre
  - misconception/cmb-is-photo-of-t-equals-zero
  - misconception/dark-matter-and-dark-energy-are-the-same
  - misconception/observable-radius-equals-age-times-c
  - misconception/hubble-time-equals-exact-age
---

# Cosmology 宇宙学

> *[[Hubble's Law and the Expanding Universe]] read two clues from nearby galaxies — distance and redshift — and found that space is expanding. Yet expansion alone leaves the biggest questions unanswered: What is the universe actually made of? Why did nuclear fusion stop at 75% hydrogen and 25% helium? Why does the sky glow at 2.7255 K in every direction? And if gravity pulls everything inward, why is expansion **speeding up**? Cosmology turns the whole universe into a single dynamical system, and reads three ancient fossils — the cosmic microwave background, primordial nuclei, and distant supernovae — to reconstruct its 13.8-billion-year biography and its ultimate fate.*

## Definition

### Formal

**Physical cosmology** is the study of the universe's large-scale structure, thermal history, energy composition, and dynamical evolution. Built on the **cosmological principle** — that on scales above $\sim 100\text{ Mpc}$ the universe is **homogeneous** (the same everywhere) and **isotropic** (the same in every direction) — its evolution is governed by the **Friedmann equation** for the scale factor $a(t)$ (normalised to $a(t_0) = 1$ today):

$$\boxed{\;H(t)^2 \equiv \left(\frac{1}{a}\frac{da}{dt}\right)^2 = \frac{8\pi G}{3}\rho - \frac{k c^2}{a^2} + \frac{\Lambda c^2}{3}\;}$$

Here $\rho(t)$ is the total mass-energy density (matter plus radiation), $k \in \{-1, 0, +1\}$ sets the spatial curvature (open, flat, or closed), and $\Lambda$ is the **cosmological constant** (dark energy). Setting $k = 0$ and $\Lambda = 0$ defines today's **critical density**:

$$\boxed{\;\rho_c = \frac{3 H_0^2}{8\pi G}\;}$$

Every component $i$ is expressed as a dimensionless **density parameter** $\Omega_i = \rho_{i,0}/\rho_c$, so the flat-space condition becomes simply $\sum \Omega_i = 1$.

### Intuitive

Think of throwing a stone straight up from Earth ([[Gravitational Fields]]): its kinetic energy fights its gravitational potential energy, deciding whether it falls back (**Big Crunch**), coasts to rest at infinity (**critical/flat**), or escapes forever (**open**). The Friedmann equation is that exact energy-conservation balance applied to an expanding sphere of space — except with two astonishing twists that Newton never saw coming: space itself contains an invisible **dark matter** scaffolding five times heavier than ordinary atoms, and an even larger **dark energy** term ($\Lambda$) that acts like a tiny outward push built into empty space, winning the tug-of-war once matter dilutes!

### 中文锚点

想象你站在一间满是浓白蒸汽的桑拿房里：远处墙上的光撞到水雾就四处乱弹，你眼前白茫茫一片，根本看不清几厘米外的东西。突然窗户打开，室温降到露点以下，水雾瞬间凝结、消散，空气一下子变得透明——那一刻从房间每个角落发出的光，终于能沿直线飞进你的眼睛。早期宇宙就像这间蒸汽房：大爆炸后的头 38 万年里，到处都是炽热的自由电子和质子，光像陷在浓雾里一样走不出直线；等宇宙膨胀冷却到约 $3000\text{ K}$，电子和原子核结合成中性原子，宇宙之雾瞬间消散，那批古老的光从此自由飞向四面八方，随着空间不断膨胀，波长被拉长到原来的上千倍以上，成了今天弥漫全天的 $2.7\text{ K}$ 宇宙微波背景辐射。宇宙学做的，就是读懂这类“宇宙化石”——微弱的余晖、原初氢和氦的比例，以及引力与暗能量的拔河——去还原整个宇宙的过去，并推知它的最终命运。

![[cosmology-cmb-comic.webp|740]]

---

## Key Vocabulary

| English | 中文 | Meaning / gotcha |
|---|---|---|
| cosmological principle | 宇宙学原理 | at large scales ($\gtrsim 100\text{ Mpc}$), the universe is homogeneous and isotropic |
| scale factor $a(t)$ | 尺度因子 | dimensionless size of comoving space ($a = 1$ today; $1 + z = 1/a$) |
| critical density $\rho_c$ | 临界密度 | total density needed for spatially flat geometry ($\approx 8.53 \times 10^{-27}\text{ kg m}^{-3} \approx 5.1\text{ H atoms/m}^3$) |
| density parameter $\Omega_i$ | 密度参数 | $\rho_{i,0}/\rho_c$: fraction of critical density carried by matter, radiation, or dark energy |
| recombination | 复合（退耦） | epoch ($t \approx 380{,}000\text{ yr}, T \approx 3000\text{ K}$) when electrons bound to nuclei and space turned transparent |
| CMB (cosmic microwave background) | 宇宙微波背景辐射 | $2.7255\text{ K}$ thermal blackbody glow from recombination, redshifted by $1+z \approx 1100$ |
| BBN (Big Bang nucleosynthesis) | 大爆炸原初核合成 | fusion of protons and neutrons at $t \approx 3\text{ min}$ producing $\sim 75\%$ H and $\sim 25\%$ $^4\text{He}$ by mass |
| dark matter | 暗物质 | non-luminous, gravitating matter ($\sim 26.6\%$) holding galaxies and clusters together |
| dark energy ($\Lambda$) | 暗能量 | uniform energy of space ($\sim 68.5\%$) driving accelerated cosmic expansion |
| ΛCDM model | ΛCDM 标准模型 | standard cosmological model: Cosmological Constant ($\Lambda$) + Cold Dark Matter |

> [!warning] Terminology trap — Dark Matter vs Dark Energy
> Despite sharing the word "dark", **dark matter and dark energy pull in opposite directions**. Dark matter ($\Omega_{\rm dm} \approx 0.266$) is *attractive*: it clumps into halos around galaxies and slows cosmic expansion down. Dark energy ($\Omega_\Lambda \approx 0.685$) is *repulsive*: it stays uniformly smooth everywhere and makes cosmic expansion speed up.

---

## 1. The Friedmann equation — cosmic dynamics from energy conservation

Remarkably, you can derive the Friedmann equation cleanly using Newtonian gravity (the full [[General Relativity]] derivation yields the *exact same* equation!).

Take a uniform expanding sphere of radius $R(t) = a(t)\,r_0$ and mass density $\rho(t)$, with total enclosed mass $M = \frac{4}{3}\pi R^3 \rho$. Place a test galaxy of mass $m$ on its surface. By Newton's shell theorem ([[Gravitational Fields]]), only the mass inside radius $R$ pulls on it, so its total mechanical energy $E = K + U$ is conserved:

$$\frac{1}{2}m\left(\frac{dR}{dt}\right)^2 - \frac{GMm}{R} = E.$$

Substitute $M = \frac{4}{3}\pi R^3 \rho$ and $R(t) = a(t)\,r_0$, then divide both sides by $\frac{1}{2}m R^2$:

$$\left(\frac{1}{a}\frac{da}{dt}\right)^2 = \frac{8\pi G}{3}\rho + \frac{2E}{m r_0^2\,a^2}.$$

Identifying the constant energy term $\frac{2E}{m r_0^2} = -k c^2$ recovers the curvature term of General Relativity (total energy $E < 0 \iff k = +1$ bound/closed; $E = 0 \iff k = 0$ flat; $E > 0 \iff k = -1$ unbound/open)! Adding Einstein's cosmological constant $\Lambda$ completes the Friedmann equation.

### How each ingredient dilutes as space stretches

As the scale factor $a(t)$ grows, the three constituents of the universe scale completely differently:

| Constituent | Scaling with $a$ | Why | Share today (Planck 2018) |
|---|---|---|---|
| **Matter** (atoms + dark matter) | $\rho_m \propto a^{-3}$ | Same number of particles inside a volume $V \propto a^3$ | **$31.5\%$** ($4.9\%$ atoms + $26.6\%$ dark matter) |
| **Radiation** (photons + relativistic $\nu$) | $\rho_r \propto a^{-4}$ | Number density dilutes as $a^{-3}$ **and** each photon's wavelength stretches $\lambda \propto a$ ($E = hc/\lambda \propto a^{-1}$) | **$< 0.01\%$** ($\Omega_r \approx 9.2 \times 10^{-5}$) |
| **Dark energy ($\Lambda$)** | $\rho_\Lambda = \text{const} \propto a^0$ | Energy belongs to empty space itself — doubling the volume doubles the total vacuum energy | **$68.5\%$** |

Read the whole history of the universe straight off those three exponents!
- **Early universe ($a \ll 1$):** $a^{-4}$ wins → **radiation-dominated** (first ~50,000 years).
- **Middle universe:** $a^{-3}$ overtakes $a^{-4}$ → **matter-dominated**, allowing gravity to clump gas into stars and galaxies (50,000 yr to ~9.8 Gyr).
- **Late universe (today and future):** $a^{-3}$ dilutes away while $a^0$ refuses to budge → **dark-energy-dominated**, switching expansion from deceleration to **acceleration** about 4 billion years ago!

![[cosmology-expansion-and-budget.svg|760]]

![[cosmology-friedmann.mp4]]
*Four Friedmann universes sharing today's exact expansion rate $H_0$: rewinding to $a = 0$ reveals the 9.7 Gyr age crisis of a matter-only universe (younger than the oldest stars) and how dark energy stretches our cosmic age to 13.8 Gyr before bending the future upward into accelerating expansion.*

### Solving the Cosmic Age Crisis

Setting $H_0 = 67.4\text{ km s}^{-1}\text{ Mpc}^{-1} = 2.184 \times 10^{-18}\text{ s}^{-1}$ (Planck 2018) gives a Hubble time $1/H_0 = 14.51\text{ Gyr}$ and critical density $\rho_c = \mathbf{8.53 \times 10^{-27}\text{ kg m}^{-3}}$ (just **$5.1$ hydrogen atoms per cubic metre**!). Integrate the Friedmann equation $t_0 = \frac{1}{H_0}\int_0^1 \frac{da}{a\sqrt{\Omega_r a^{-4} + \Omega_m a^{-3} + \Omega_k a^{-2} + \Omega_\Lambda}}$ (verified numerically in [`cosmology-lab.py`](cosmology-lab.py)):

- **Flat matter-only universe ($\Omega_m = 1, \Omega_\Lambda = 0$, Einstein–de Sitter):** $t_0 = \dfrac{2}{3H_0} = \mathbf{9.67\text{ Gyr}}$. That triggered a genuine crisis in the 1990s — the oldest globular-cluster stars are $\sim 12.5\text{–}13.5\text{ Gyr}$ old, older than a matter-only universe!
- **Flat ΛCDM universe ($\Omega_m = 0.315, \Omega_\Lambda = 0.685$):** because expansion was slower in the past before dark energy accelerated it, the universe needed *more* time to reach today's size: $t_0 = \mathbf{13.79\text{ Gyr}}$ (matching Planck's $13.80 \pm 0.02\text{ Gyr}$ and comfortably older than every star!).

---

## 2. The Cosmic Microwave Background — fossil of a transparent sky

In 1964, Arno Penzias and Robert Wilson tried to scrub a stubborn $3\text{ K}$ microwave hiss out of a Bell Labs horn antenna — even clearing pigeons out of the horn — before realising they were hearing the afterglow of the Big Bang (the full human story lives in [[The Pigeons and the Beginning of Everything]]).

### Why the fog cleared at $3000\text{ K}$, not $160{,}000\text{ K}$

A neutral hydrogen atom has an ionisation energy of $13.6\text{ eV}$ ([[Energy Levels and Line Spectra]]), which corresponds to a thermal temperature $E / k_B \approx 158{,}000\text{ K}$. Naively, you might expect protons and electrons to combine into neutral atoms as soon as the universe cooled below $\sim 158{,}000\text{ K}$. Why did recombination wait until **$T \approx 3000\text{ K}$** ($k_B T \approx 0.26\text{ eV}$, fifty times cooler)?

Because **photons outnumber protons by more than a billion to one** ($\eta \approx 6 \times 10^{-10}$ baryons per photon). Even when the *average* photon energy sits well below $13.6\text{ eV}$, the high-energy exponential tail of the Planck distribution still contains more ionising photons than there are hydrogen atoms! Only around $T \approx 3000\text{ K}$ ($t \approx 380{,}000\text{ yr}$) did the high-energy photon tail finally drop low enough for neutral hydrogen to survive, abruptly clearing the electron fog.

Since recombination, space has stretched by $1 + z \approx 3000 / 2.7255 \approx \mathbf{1100}$. As [[Hubble's Law and the Expanding Universe]] showed, stretching every photon wavelength by $(1+z)$ preserves a blackbody spectrum while dropping its temperature as $T \propto 1/a$. Today COBE's FIRAS instrument measures the most perfect blackbody curve ever recorded in nature: **$T_0 = 2.7255 \pm 0.0006\text{ K}$**, deviating by less than 50 parts per million, peaking at $\nu_{\max} = \mathbf{160.2\text{ GHz}}$ ($\lambda_{\max} = \mathbf{1.063\text{ mm}}$ in wavelength units).

Superimposed on that smooth $2.7255\text{ K}$ glow are tiny temperature ripples of **$\Delta T / T \sim 10^{-5}$** (tens of microkelvin), mapped by WMAP and Planck. Those ripples are sound waves frozen in the primordial plasma — the slightly denser patches that gravity later grew into every galaxy, star, and planet!

![[cosmology-cmb-and-rotation.svg|760]]

---

## 3. Big Bang Nucleosynthesis — why the universe is 75% H and 25% He

Three minutes after the Big Bang — **380,000 years *before* the CMB** — the universe was hot enough ($T \sim 10^9\text{ K}$) to act as a brief nuclear fusion reactor ([[Nuclear Physics]]). You can calculate the primordial helium abundance from scratch in three steps:

1. **Weak freeze-out ($t \approx 1\text{ s},\; k_B T_f \approx 0.80\text{ MeV}$):** A neutron is heavier than a proton by $\Delta m c^2 = 1.293\text{ MeV}$. While weak reactions ($p + e^- \leftrightarrow n + \nu_e$) run faster than cosmic expansion, the Boltzmann factor sets their ratio:
   $$\frac{n}{p} = \exp\!\left(-\frac{\Delta m c^2}{k_B T_f}\right) = \exp\!\left(-\frac{1.293}{0.80}\right) \approx 0.199 \approx \frac{1}{5}.$$
   Below $0.80\text{ MeV}$, expansion outpaces weak interactions and the ratio freezes out.
2. **Free neutron decay during the deuterium bottleneck ($t \approx 1\text{ s} \to 250\text{ s}$):** Protons and neutrons cannot immediately fuse into $^4\text{He}$ because the first stepping-stone, deuterium ($^2\text{H}$, binding energy only $2.22\text{ MeV}$), is immediately blasted apart by the billion-to-one photon bath until $T$ drops below $\sim 0.08\text{ MeV}$. During those ~4 minutes, free neutrons beta-decay ($\tau_n \approx 879\text{ s}$), lowering the ratio from $1/5$ down to **`1/7`** ($0.1424$ in `cosmology-lab.py`).
3. **Locking neutrons into $^4\text{He}$:** Once deuterium survives, nuclear fusion rapidly sweeps almost every surviving neutron into tightly bound helium-4 nuclei ($2p + 2n$). Out of every $1$ neutron and $7$ protons (or $2$ neutrons and $14$ protons = $16$ nucleons total), those $2$ neutrons pair with $2$ protons to build one $^4\text{He}$ nucleus of mass $4$, leaving $12$ protons as hydrogen:
   $$\boxed{\;Y_p = \frac{\text{mass of }{}^4\text{He}}{\text{total baryon mass}} = \frac{4 \cdot (n/2)}{p + n} = \frac{2(n/p)}{1 + (n/p)} = \frac{2(1/7)}{1 + 1/7} = \frac{2}{8} = 25\%.\;}$$

Observed primordial gas clouds measure **$Y_p \approx 24.5\%$** (with trace deuterium $\sim 2.5 \times 10^{-5}$ and lithium-7 $\sim 10^{-10}$). Because there are **no stable nuclei with mass number $A = 5$ or $A = 8$**, Big Bang fusion stalled at helium — every atom of carbon, oxygen, and iron in your body had to wait hundreds of millions of years to be forged inside stars ([[Stellar Evolution]]).

---

## 4. The Dark Sector — two invisible pillars

### Dark Matter ($26.6\%$): gravity without light

If a spiral galaxy's mass lived only in its visible stars and gas, stars orbiting outside the bright core should follow Kepler's law $v(r) = \sqrt{GM/r} \propto r^{-1/2}$ ([[Gravitational Fields]]). In the 1970s, Vera Rubin and Kent Ford measured orbital speeds far out in spiral galaxies and found the curves stayed **stubbornly flat** ($v \approx \text{const}$ — right panel of the figure above). A flat $v(r)$ requires enclosed mass $M(r) \propto r$ extending far beyond the visible stars!

Three completely independent lines of evidence now converge on the exact same $26.6\%$ dark-matter budget:
1. **Galaxy rotation curves & cluster velocities** (Zwicky 1933; Rubin & Ford 1970s).
2. **Gravitational lensing** ([[General Relativity]]): galaxy clusters bend background galaxy light far more strongly than visible matter can explain — and in the colliding **Bullet Cluster**, the lensing mass passed straight through the collision while the glowing ordinary gas slammed and slowed in the middle!
3. **CMB acoustic peaks & BBN deuterium:** primordial deuterium limits ordinary baryonic matter strictly to **$4.9\%$**, yet total gravitating matter needed by the CMB peaks is **$31.5\%$** — proving the missing **$26.6\%$ cannot be ordinary dark planets, dim stars, or cold gas**; it must be non-baryonic!

### Dark Energy ($68.5\%$): cosmic acceleration

In 1998, two competing teams (Perlmutter, Schmidt, Riess — 2011 Nobel Prize) measured distant Type Ia supernovae expecting to see how much gravity had *slowed* expansion. Instead, distant supernovae were **~25% dimmer (farther away)** than a decelerating universe predicted: cosmic expansion has been **accelerating**. The simplest model consistent with every dataset so far is Einstein's cosmological constant $\Lambda$ — a uniform vacuum energy density with negative pressure $P = -\rho_\Lambda c^2$ — though whether $\Lambda$ is truly constant or slowly evolving remains one of the biggest open questions in physics.

> [!info] Beyond syllabus — The observable universe is 92 billion light-years across, not 27.6
> Recall that the universe is $13.8\text{ billion years}$ old. A common surprise is that the most distant matter we can see today sits **`46.1 billion light-years` away** (diameter **`92.3 Gly`**, integrated directly in `cosmology-lab.py` via $d_p = c \int_0^{t_0} \frac{dt}{a(t)}$), not $13.8\text{ Gly}$! Why? Because space behind and ahead of each photon kept expanding while the photon spent 13.8 billion years travelling toward us — like an ant walking at $1\text{ cm/s}$ across a rubber band that stretches while it walks. Nothing travelled faster than $c$ locally; space itself expanded.

---

## Where this is the working tool

- **Precision satellite astronomy (COBE, WMAP, Planck, Euclid, JWST):** Measuring six numbers of the ΛCDM model ($\Omega_b, \Omega_c, H_0, n_s, A_s, \tau$) to percent-level accuracy from full-sky microwave maps and deep-field galaxy surveys.
- **Particle physics beyond the Standard Model:** Cosmology sets the tightest bounds on the sum of neutrino masses ($\sum m_\nu < 0.12\text{ eV}$), rules out extra light particle families via BBN helium abundance, and drives underground dark-matter detectors (XENON, PandaX, LZ) searching for non-baryonic particles ([[Particle Physics]]).

---

## Worked examples

### Example 1: Estimating critical density and hydrogen-atom equivalent

Given $H_0 = 67.4\text{ km s}^{-1}\text{ Mpc}^{-1}$ ($1\text{ Mpc} = 3.086 \times 10^{22}\text{ m}$), $G = 6.674 \times 10^{-11}\text{ m}^3\text{ kg}^{-1}\text{ s}^{-2}$, and proton mass $m_p = 1.673 \times 10^{-27}\text{ kg}$, calculate today's critical density $\rho_c$ and express it as hydrogen atoms per cubic metre.

*Trigger:* Given $H_0$ in astronomical units, asked for flat-universe critical density $\rho_c$. *Tool:* Convert $H_0$ to SI ($\text{s}^{-1}$), then apply $\rho_c = \dfrac{3H_0^2}{8\pi G}$ (§1).

- **Step 1 — Convert $H_0$ to SI:**
  $$H_0 = \frac{67.4 \times 10^3\text{ m s}^{-1}}{3.086 \times 10^{22}\text{ m}} = 2.184 \times 10^{-18}\text{ s}^{-1}.$$
- **Step 2 — Substitute into $\rho_c = \dfrac{3 H_0^2}{8\pi G}$:**
  $$\rho_c = \frac{3 \times (2.184 \times 10^{-18})^2}{8\pi \times 6.674 \times 10^{-11}} = \frac{1.431 \times 10^{-35}}{1.677 \times 10^{-9}} = \mathbf{8.53 \times 10^{-27}\text{ kg m}^{-3}}.$$
- **Step 3 — Divide by $m_p$:**
  $$n_H = \frac{8.53 \times 10^{-27}}{1.673 \times 10^{-27}} \approx \mathbf{5.1\text{ H atoms m}^{-3}}.$$
  *(And since ordinary atoms make up only $4.9\%$ of $\rho_c$, average baryonic density across space is only about **1 hydrogen atom per 4 cubic metres**!)*

---

### Example 2: What if the free neutron lifetime had been half as long?

Suppose free neutrons decayed twice as fast, so that by the time Big Bang fusion started ($t \approx 250\text{ s}$), the neutron-to-proton ratio had fallen to $n/p = 1/11$ instead of $1/7$. Calculate the resulting primordial $^4\text{He}$ mass fraction $Y_p$, and explain physically what happens to the fraction of hydrogen left for stars.

*Trigger:* Given $n/p$ at nucleosynthesis onset, asked for primordial helium-4 mass fraction $Y_p$. *Tool:* Nucleon conservation into $^4\text{He}$: $Y_p = \dfrac{2(n/p)}{1 + (n/p)}$ (§3).

- **Step 1 — Apply $Y_p = \dfrac{2(n/p)}{1 + (n/p)}$:**
  $$Y_p = \frac{2(1/11)}{1 + 1/11} = \frac{2/11}{12/11} = \frac{2}{12} \approx \mathbf{16.7\%}.$$
- **Step 2 — Physical interpretation:** Fewer surviving neutrons mean less helium-4 forms ($16.7\%$ instead of $25\%$) and **more primordial hydrogen survives** ($83.3\%$ instead of $75\%$), giving future stars slightly larger initial hydrogen fuel reserves.

---

## Check your understanding

1. Why does radiation energy density fall as $a^{-4}$ while matter density falls only as $a^{-3}$?
2. If you observe a galaxy at cosmological redshift $z = 9$, how many times smaller was the scale factor $a$ when that light left the galaxy, and how hot was the CMB at that time?
3. Why did a flat matter-only universe ($\Omega_m = 1, \Omega_\Lambda = 0$) clash with the observed ages of the oldest stars, and how does dark energy resolve the conflict?
4. Name **two** distinct pieces of evidence showing that dark matter cannot simply be ordinary dim planets or cold hydrogen clouds.

> [!success]- Check your reasoning
> 1. Both matter and photons dilute in number per unit volume as $a^{-3}$ as space expands, **plus** every photon's wavelength stretches with space ($\lambda \propto a$), cutting each photon's energy $E = hc/\lambda \propto a^{-1}$ — giving $a^{-3} \times a^{-1} = a^{-4}$.
> 2. From $1 + z = 1/a$, at $z = 9$ we have $a = 1/10$ (space was **10 times smaller**). Since $T \propto 1/a$, the CMB temperature was $10 \times 2.7255\text{ K} \approx \mathbf{27.3\text{ K}}$.
> 3. A flat matter-only universe has $t_0 = \frac{2}{3H_0} \approx 9.7\text{ Gyr}$, younger than $\sim 13\text{ Gyr}$ globular-cluster stars. Dark energy caused the universe to expand *more slowly* in the past before accelerating recently, stretching the elapsed time from $a = 0$ to $a = 1$ up to **$13.8\text{ Gyr}$**.
> 4. (i) **BBN deuterium & helium abundances** cap total baryonic matter (atoms) strictly at $\sim 4.9\%$ of $\rho_c$, far short of the $\sim 31.5\%$ total gravitating matter; (ii) **CMB acoustic-peak ratios** independently measure baryons ($\sim 4.9\%$) versus non-interacting cold dark matter ($\sim 26.6\%$), confirmed visually by the Bullet Cluster's lensing–gas separation.

---

## Common Misconceptions

### 1. "The Big Bang was an explosion at one point inside empty space."

No — there was no pre-existing empty room waiting to be filled. The Big Bang was the rapid expansion **of space itself**, happening everywhere at once. That is why every galaxy sees every other distant galaxy receding, and why the CMB arrives uniformly from every direction in the sky.

### 2. "The CMB is a photograph of the exact instant $t = 0$."

The CMB comes from **recombination at $t \approx 380{,}000\text{ years}$**, when neutral atoms formed and space became transparent. Light emitted earlier scattered endlessly inside the opaque plasma fog and cannot reach us directly.

### 3. "Dark matter and dark energy are two names for the same mysterious stuff."

They behave oppositely: **dark matter** clumps gravitationally around galaxies and decelerates expansion; **dark energy** stays smooth throughout space and accelerates expansion.

### 4. "Because the universe is 13.8 billion years old, nothing we can see can be more than 13.8 billion light-years away."

Light travelled for 13.8 billion years, *while space stretched underneath it*. Regions that emitted the CMB photons we receive today have since expanded to **$46.1\text{ billion light-years}$** away (making the observable universe $\sim 92\text{ billion light-years}$ across).

### 5. "The Hubble time $1/H_0$ is the exact age of the universe."

$1/H_0 \approx 14.5\text{ Gyr}$ assumes a **constant** expansion rate ($a \propto t$). Gravity slowed expansion early on and dark energy sped it up recently; the near-equality between $1/H_0$ ($14.5\text{ Gyr}$) and the true ΛCDM age ($13.8\text{ Gyr}$) is a remarkable partial cancellation between early deceleration and late acceleration!

---

## Exam Notes

### Cambridge IGCSE 0625 (§6.2.3) & Cambridge A-Level 9702 (§25.3)

- **Core exam home lives in [[Hubble's Law and the Expanding Universe]]:** `0625 §6.2.3` tests redshift, $v = H_0 d$, $1/H_0$ as an age estimate, and qualitative CMBR origin/stretching; `9702 §25.3` tests Doppler/cosmological redshift, Hubble's law, and Big Bang evidence.
- **Beyond-syllabus enrichment here:** the Friedmann equation, critical density $\rho_c$, BBN $n/p$ freeze-out calculation, dark matter rotation curves, dark energy acceleration, and exact ΛCDM age integrals are university-bridge enrichment — never required to be derived in 0625 or 9702, though they deepen every qualitative Big Bang explanation.

### IB Physics (2025 guide)

- The 2025 IB Physics guide covers stellar properties and evolution in Theme E.5 ([[Stellar Luminosity and Size]], [[Stellar Evolution]]), **without** a dedicated cosmology derivation unit (earlier 2016 Option D Astrophysics covered Friedmann/CMB/dark energy, now retired in the 2025 guide).

### Where it is *not* examined

- **AP Physics 1, AP Physics 2, AP Physics C (Mechanics & E&M):** Cosmology is not examined.
- **Cambridge 0625 & 9702:** Do not examine the Friedmann equation, BBN abundances, dark matter halo profiles, or dark energy quantitatively (only the expansion/CMB core in [[Hubble's Law and the Expanding Universe]]).

---

## Connections

- **Direct parent:** [[Hubble's Law and the Expanding Universe]] — $v = H_0 d$, scale factor $a(t)$, redshift $1+z = a_{\rm obs}/a_{\rm emit}$, and the qualitative CMB/Big Bang exam core.
- **Physics foundations:** [[Gravitational Fields]] — shell theorem behind the Friedmann equation and Keplerian rotation curves $v = \sqrt{GM/r}$; [[General Relativity]] — spacetime curvature, gravitational lensing, and the cosmological constant $\Lambda$; [[Nuclear Physics]] — binding energy, beta decay, and Big Bang nucleosynthesis; [[Energy Levels and Line Spectra]] — hydrogen ionisation energy ($13.6\text{ eV}$) and recombination; [[Stellar Luminosity and Size]] — blackbody radiation, Wien's law, and Type Ia standard candles.
- **Where cosmic chemistry continues:** [[Stellar Evolution]] — forging carbon, oxygen, and iron after BBN stops at helium; [[Particle Physics]] — the Standard Model's missing pieces (dark matter, neutrino masses, baryon asymmetry).
- **Story & Meta companions:** [[The Pigeons and the Beginning of Everything]] — Penzias & Wilson's 1964 discovery of the CMB; [[Henrietta Leavitt and the Cosmic Yardstick]] — calibrating the cosmic distance ladder; [[The Gift of the Gradient]] — why the tiny $10^{-5}$ CMB ripples seeded every structure in the universe.

---

## LaTeX Reference

| Symbol | LaTeX | Notes |
|---|---|---|
| $\dfrac{1}{a}\dfrac{da}{dt}$ | `\dfrac{1}{a}\dfrac{da}{dt}` | Hubble parameter $H(t)$ (never use $\dot{a}$ in prose) |
| $\rho_c = \dfrac{3H_0^2}{8\pi G}$ | `\rho_c = \dfrac{3H_0^2}{8\pi G}` | Critical density for spatially flat geometry |
| $\Omega_m, \Omega_\Lambda, \Omega_r$ | `\Omega_m, \Omega_\Lambda, \Omega_r` | Dimensionless density parameters ($\rho_i / \rho_c$) |
| $Y_p \approx 25\%$ | `Y_p \approx 25\%` | Primordial helium-4 mass fraction from BBN |
