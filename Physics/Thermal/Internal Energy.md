---
chinese: 内能 (nèinéng)
aliases:
  - 内能
prerequisites:
  - "[[Kinetic Theory and the Ideal Gas]]"
  - "[[Work, Energy and Power]]"
leads_to:
  - "[[Heat Transfer]]"
  - "[[First Law of Thermodynamics]]"
  - "[[Specific Heat Capacity]]"
  - "[[Entropy and the Second Law]]"
  - "[[Thermal Expansion]]"
tags:
  - subject/physics
  - domain/thermal-physics
  - level/A-Level
  - level/IGCSE-extension
  - curriculum/Cambridge-9702
  - curriculum/Cambridge-0625
  - curriculum/IB-Physics
  - curriculum/AP-Physics-2
  - syllabus/9702-16-1
  - type/definition
  - type/derivation
  - notation/U-internal-energy
  - notation/k-boltzmann
  - notation/degrees-of-freedom
  - misconception/internal-energy-is-heat
  - misconception/internal-energy-equals-temperature
  - misconception/bulk-motion-is-internal-energy
  - misconception/ideal-gas-internal-energy-depends-on-pressure
  - misconception/temperature-always-rises-with-energy
  - type/deep
---

# Internal Energy 内能

> *A hot object does not "contain heat." Heat is energy on the move — a transaction, not a balance. What the object holds is **internal energy**: the summed, invisible energy of $10^{23}$ molecules jiggling, spinning, and tugging on one another. This card opens the box that [[Kinetic Theory and the Ideal Gas|kinetic theory]] built. It takes the single-molecule result $\langle E_k\rangle = \tfrac{3}{2}kT$, adds it up over the whole population, splits the total into the part that is **motion** (kinetic) and the part that is **bonds** (potential), and arrives at the quantity $U$ that the [[First Law of Thermodynamics|first law]] will spend. For a fixed amount of monatomic ideal gas the answer is startlingly clean: $U = \tfrac{3}{2}NkT$ — internal energy then depends on temperature alone.*

## Definition

The **internal energy** $U$ of a body is the **total of all the microscopic energies of its molecules** — the sum of

- their **random kinetic energy** (translation, and for non-point molecules also rotation and vibration), plus
- the **potential energy** stored in the forces *between* the molecules.

$$U = \underbrace{\sum_i (E_k)_i}_{\text{random molecular motion}} \;+\; \underbrace{\sum_{i<j} (E_p)_{ij}}_{\text{intermolecular bonds}}$$

The word **internal** is doing real work. $U$ is measured in the **rest frame of the body**, and it excludes two things you might expect: the ordered kinetic energy of the body moving *as a whole*, and the gravitational potential energy of the body sitting in an external field. A cricket ball in flight has bulk kinetic energy $\tfrac{1}{2}Mv^2$ and gravitational PE $Mgh$, but its *internal* energy is the molecular chaos sealed inside — the **same** whether the ball is screaming through the air or resting on the grass at the same temperature.

![[internal-energy-decomposition.svg|640]]

$U$ is a **state function**: it depends only on the present state of the body (for a gas, on $T$ and $V$), never on the route taken to get there. That single property is what makes the [[First Law of Thermodynamics|first law]] work, and it gets its own section below.

### 中文锚点

端着一杯水走得快一点，水杯整体的动能增加了，水却不会因此自动变热。内能关心的是里面：分子怎样无规则地运动，彼此的相互作用储存着多少能量，而不是整杯水跑得多快。一杯热咖啡慢慢凉下来，是这份内部的能量在向周围转移。把“整个东西在动”和“里面的微观世界在动”分开，就抓住了“内”这个字。

## The two ingredients — motion and bonds

**The kinetic part** is the one [[Kinetic Theory and the Ideal Gas|kinetic theory]] already measured: molecules fly, spin, and (at high temperature) vibrate, and the average translational share is $\langle E_k\rangle = \tfrac{3}{2}kT$ per molecule. This is the part **temperature reads** — heat the body and this term grows.

**The potential part** is new, and it lives in the **forces between molecules**. Two neutral molecules feel a force that depends on their separation $r$: a weak attraction when far apart, a violent repulsion when pushed too close, and a balance point in between. Plot the potential energy against $r$ and you get a **well**:

![[internal-energy-potential-well.svg|697]]

- at large $r$, $E_p \approx 0$ — molecules too far apart to feel each other (this is the chosen **zero reference**);
- as they approach, attraction *lowers* $E_p$ into the well (it goes **negative**);
- at the **equilibrium separation** $r_0$ the well bottoms out — where an undisturbed pair sits;
- forced closer than $r_0$, repulsion drives $E_p$ steeply **positive**.

> [!tip] Does potential energy have a direction? No — the sign is a *height*, not an arrow
> $E_p$ is a **scalar**; it has no direction. Its sign is only a comparison to a chosen **zero level** — here, two molecules infinitely far apart, not interacting.
> - **Attraction makes it negative.** Falling together from infinity, the attractive force does positive work and energy is released, dropping the pair *below* the reference, into the well. "Bound" literally means "below zero": you must *pay that energy back* to climb out to infinity again.
> - **Repulsion makes it positive.** Forcing the molecules closer than $r_0$ means doing work *against* the repulsion — like compressing a spring — lifting the energy *above* the reference.
>
> So the sign answers "bound, or compressed?", not "which way?". The direction lives in the **force**, which is the *slope* of this curve: $F = -\dfrac{dE_p}{dr}$. Force points "downhill" toward lower $E_p$ — outward on the steep left wall, inward on the gentle right slope, zero at the bottom $r_0$. (It is the same $F = -dE_p/dx$ that gives a stretched spring its restoring pull — see [[Hooke's Law for Springs]].)

Because the well is negative, a **bound** group of molecules carries *less* energy than the same molecules set free. That is the whole story of phase changes: a gas (molecules far apart, $E_p \approx 0$) sits *higher* than the liquid or solid it condensed from, so you must pour energy in to climb back out of the well.

**And the steep positive wall?** A molecule never *rests* up there — that region is visited only **briefly**, at the instant of closest approach in a collision. Two molecules rushing together trade kinetic energy for potential as they climb the wall; at the turning point their approach speed is momentarily zero and the energy is *all* potential; then the wall flings them back apart, turning it into kinetic energy again. This kinetic-to-potential-and-back exchange, over in about $10^{-13}\,\text{s}$, is exactly the **perfectly elastic collision** that [[Kinetic Theory and the Ideal Gas|kinetic theory]] assumed. The steepness of that wall is also why liquids and solids are nearly **incompressible** — squeezing $r$ below $r_0$ costs enormous energy — and, in the end, why your hand does not pass through a table.

> [!tip] The bond is a spring — that's why [[Hooke's Law for Springs|Hooke's law]] exists
> Near the bottom, every smooth potential well is approximately a **parabola** (the Taylor expansion of any minimum). So a molecule near $r_0$ feels a restoring force proportional to its displacement — it behaves like a tiny **spring**. This is the microscopic origin of [[Hooke's Law for Springs|Hooke's law]] and of why a heated solid's atoms perform [[Simple Harmonic Motion|simple harmonic motion]] about their lattice sites. The "spring constant" of the bond *is* the curvature of the well.

## The molecular model of the three states

The split into KE and PE is exactly what distinguishes a solid, a liquid, and a gas — same molecules, different shares of the two terms:

| State | Molecular picture | Kinetic energy | Potential energy |
|---|---|---|---|
| **Solid** | particles vibrate near fixed positions | set by temperature and active modes | bound interactions; zero reference must be stated |
| **Liquid** | particles remain close but rearrange | set by temperature, not automatically larger than in a solid | interaction configuration changes during melting |
| **Gas** | particles widely separated, nearly free | translational mean $\tfrac32 kT$ in the classical ideal-gas model | approximately zero in the ideal-gas model |

Heating can change random motion and the interaction configuration. During an equilibrium phase change at fixed pressure, temperature stays constant while energy is transferred. The school particle model associates the changing internal energy chiefly with intermolecular potential energy rather than an increase in mean random kinetic energy. It does not mean every intermolecular bond disappears: liquid water remains strongly interacting. Nor is all supplied heat necessarily a change in $U$; expansion can do work on the surroundings, especially in boiling. [[Specific Heat Capacity]] and [[First Law of Thermodynamics]] provide the energy accounting.

## The ideal gas — fixed amount, temperature determines internal energy

For an **ideal gas** the model makes a clean amputation: assumption 3 of [[Kinetic Theory and the Ideal Gas|kinetic theory]] says there are **no intermolecular forces** except during collisions. No forces means **no intermolecular potential energy**, so the entire second term vanishes:

$$U = \sum_i (E_k)_i + \underbrace{\sum_{i<j}(E_p)_{ij}}_{=\,0} = N\langle E_k\rangle.$$

Substituting the kinetic-theory result $\langle E_k\rangle = \tfrac{3}{2}kT$ and using $Nk = nR$:

$$\boxed{\,U = \tfrac{3}{2}NkT = \tfrac{3}{2}nRT\,}\qquad\text{(monatomic ideal gas)}$$

Read what is — and is not — on the right-hand side. There is a $T$, and there is an amount ($N$ or $n$). There is **no $V$ and no $p$**. So:

> **For a fixed amount and composition of ideal gas, internal energy depends on temperature alone.**

This is **Joule's law**. Compress the gas, let it expand, change its pressure — as long as the temperature is unchanged, $U$ is unchanged. The reason is now transparent: $U$ is purely kinetic, the kinetic energy is set by $T$, and $T$ is the only lever. (Real gases break this slightly, because their $E_p$ term depends on how far apart the molecules are, i.e. on volume — see the beyond-syllabus section.)

## Degrees of freedom — where the $\tfrac{3}{2}$ comes from

Why $\tfrac{3}{2}$? Because a point molecule can move in **three independent directions** — $x$, $y$, $z$ — and randomness shares the energy equally among them: $\langle\tfrac{1}{2}mc_x^2\rangle = \langle\tfrac{1}{2}mc_y^2\rangle = \langle\tfrac{1}{2}mc_z^2\rangle = \tfrac{1}{2}kT$. Three of these makes $\tfrac{3}{2}kT$.

Each independent way a molecule can store energy is a **degree of freedom** (自由度, zìyóudù), and the rule generalises:

> **Equipartition theorem.** In thermal equilibrium, each *quadratic* degree of freedom holds, on average, $\tfrac{1}{2}kT$ of energy.

A *quadratic* degree of freedom is any energy term that looks like (constant)$\times$(variable)$^2$ — a $\tfrac{1}{2}mv^2$ for motion or a $\tfrac{1}{2}k x^2$ for a stretched bond. Count them and you get the internal energy:

![[internal-energy-degrees-of-freedom.svg|660]]

| Molecule | Degrees of freedom $f$ | Energy per molecule | Internal energy |
|---|---|---|---|
| **Monatomic** (He, Ar) | 3 translational | $\tfrac{3}{2}kT$ | $U = \tfrac{3}{2}nRT$ |
| **Diatomic** (N$_2$, O$_2$), room $T$ | 3 trans + 2 rotational | $\tfrac{5}{2}kT$ | $U = \tfrac{5}{2}nRT$ |
| **Diatomic**, high $T$ | 3 trans + 2 rot + 2 vibrational | $\tfrac{7}{2}kT$ | $U = \tfrac{7}{2}nRT$ |

A diatomic molecule is a tiny dumbbell: it can also **tumble** about the two axes perpendicular to its bond (spinning about the bond axis stores negligible energy), adding two rotational degrees of freedom. At high temperature the bond itself starts to **stretch and compress**, adding two more (one kinetic, one potential — a vibrating spring stores energy both ways). This is the deep reason diatomic gases have **larger heat capacities** than monatomic ones: there are simply more pockets to fill, so a given temperature rise demands more energy. ([[Specific Heat Capacity]] cashes this out as $C_V = \tfrac{f}{2}R$.)

> [!info] Beyond syllabus — the three faces of $c$, and why internal energy weighs something
> You have now met $c$ as a molecular **speed** in [[Kinetic Theory and the Ideal Gas|kinetic theory]] ($c_{\text{rms}}$); in the next card it returns as **specific heat capacity**; and you already know it as the **speed of light** in $E = mc^2$. Same letter, three jobs — read it from context. And that speed-of-light $c$ is quietly tied to *this* card.
> $E = mc^2$ says energy and mass are two views of one thing, so internal energy — being energy — **has mass**. A cooling cup of coffee literally loses mass as it radiates (about $10^{-12}$ of itself); a charged battery, a stretched spring, a hot poker are each immeasurably heavier than their cold, relaxed selves. Read it backwards through the potential well: a **bound** molecule, sitting at negative $E_p$, is *lighter* than its free atoms by (binding energy)$/c^2$. For chemical bonds that mass defect is about $10^{-10}$ — far too small to weigh. But shrink $r_0$ from molecular to **nuclear** scale and the binding energy per particle leaps a millionfold: the defect becomes about $1\%$, genuinely weighable, and it is the energy that lights the Sun. The internal energy you have been adding up *is* mass — you just cannot see it until you reach the nucleus. See [[Nuclear Physics]] for mass defect and binding energy.

## Internal energy is a state function

$U$ depends only on the **state** of the system, not on its **history**. Take a gas from state $A$ to state $B$ by any route — compress then heat, heat then compress, or some wandering path — and $\Delta U = U_B - U_A$ is the **same every time**. Around a closed cycle (back to where you started), $\Delta U = 0$.

This is not true of heat $Q$ or work $W$ separately: those are **path-dependent** — they measure *transfers along the way*, and different routes between $A$ and $B$ swap different amounts of heat and work. The miracle of the [[First Law of Thermodynamics|first law]] is that their **sum** is forced to be path-independent:

$$\Delta U = Q + W.$$

So $U$ is the **bank balance**; $Q$ and $W$ are **deposits and withdrawals**. You can reach a balance of \$100 by many sequences of transactions, but "\$100" describes the account, not how you got there. Heat and work are verbs; internal energy is a noun. (The full first law — sign conventions, $W = -p\,\Delta V$, and worked $pV$-cycles — is [[First Law of Thermodynamics]].)

## Worked Examples

**Example 1 — Internal energy of a monatomic gas (9702 §16.1).** Find the internal energy of $2.0\ \text{mol}$ of helium at $300\,\text{K}$, and the change when it is heated to $350\,\text{K}$.
$$U = \tfrac{3}{2}nRT = \tfrac{3}{2}(2.0)(8.31)(300) \approx 7.5\times10^3\,\text{J}.$$
$$\Delta U = \tfrac{3}{2}nR\,\Delta T = \tfrac{3}{2}(2.0)(8.31)(50) \approx 1.2\times10^3\,\text{J}.$$
Note $\Delta U$ needs only the temperature *change*, not the absolute temperature.

**Example 2 — Monatomic vs diatomic at the same temperature (equipartition enrichment).** One mole of helium and one mole of nitrogen are both at $300\,\text{K}$. Compare their internal energies.
$$U_{\text{He}} = \tfrac{3}{2}RT, \qquad U_{\text{N}_2} = \tfrac{5}{2}RT \;\Rightarrow\; \frac{U_{\text{N}_2}}{U_{\text{He}}} = \frac{5}{3}.$$
Both gases share the **same average translational KE** (same $T$, so the molecules have the same $\tfrac{3}{2}kT$ of flying-around energy), but nitrogen stockpiles extra energy in **rotation** — so at equal temperature it holds $\tfrac{5}{3}$ times the internal energy.

**Example 3 — Isothermal change: $\Delta U = 0$ (Joule's law).** An ideal gas is compressed slowly at constant temperature from $V_1$ to $V_2$. What is $\Delta U$?
Internal energy of an ideal gas is $U = \tfrac{3}{2}nRT$, a function of $T$ **only**. The temperature is unchanged, so
$$\Delta U = \tfrac{3}{2}nR\,\Delta T = 0.$$
Work *was* done on the gas and its volume *did* change — yet the internal energy did not move, because neither $V$ nor $p$ appears in $U$. (By the first law, the work done on the gas must have left as an equal quantity of heat: $Q = -W$.)

**Example 4 — Heating without warming (IB B.1.1; phase change).** A beaker of ice at $0\,^\circ\text{C}$ is heated steadily until it is all water at $0\,^\circ\text{C}$. The internal energy clearly rose (energy flowed in), yet the thermometer never moved. Where did the energy go?
The interaction configuration changes as the rigid solid structure gives way to a liquid. In the school molecular model, the increase is associated with potential energy while temperature and mean random kinetic energy stay unchanged. Melting does not remove every intermolecular interaction. After melting finishes, further transfer can raise the liquid’s temperature.

## Common Misconceptions

### 1. "Internal energy is heat" / "a hot body contains heat"
Heat is energy *in transit* because of a temperature difference — it exists only while flowing, like a current. Internal energy is a *property the body owns* at every instant, flowing or not. A sealed flask of gas in equilibrium has a definite internal energy but exchanges **no** heat. Say "the gas has internal energy," never "the gas has heat."

### 2. "Internal energy is the same thing as temperature"
Temperature is **intensive** (energy *per molecule*, $\propto \langle E_k\rangle$); internal energy is **extensive** (the *total*, $\propto N$). Two identical kettles at $80\,^\circ\text{C}$ have the same temperature but **twice** the combined internal energy of one. And during a phase change $U$ rises while $T$ holds perfectly still — decisive proof they are different quantities.

### 3. "A fast-moving object has more internal energy"
Bulk, **ordered** kinetic energy is not internal energy. A flying bullet and an identical resting bullet at the same temperature have the **same** internal energy — $U$ is measured in the body's own rest frame. (Slamming the bullet to a stop *converts* its bulk KE into internal energy through friction, heating it — but that is a transfer, not a pre-existing store.)

### 4. "The internal energy of an ideal gas depends on its pressure or volume"
For an **ideal** gas, $U = \tfrac{3}{2}nRT$ — there is no $p$ and no $V$ in the formula. Squeeze it isothermally into half the volume at double the pressure and $U$ is **exactly unchanged**. Only $T$ matters (Joule's law). The trap is imagining a compressed gas is "more energetic"; it is only more energetic if it is also **hotter**.

### 5. "Adding energy always raises the temperature"
Not during a phase change. During an equilibrium phase change at fixed pressure, energy can change the interaction configuration while temperature stays constant. Expansion work may also take part of the supplied heat. Temperature is not a measure of the total internal-energy store.

## Exam Notes

### Cambridge 9702 — §16.1, with §15.3 and §16.2 connections

§16.1 specifies internal energy as a state-dependent sum of random molecular kinetic and potential energies, and relates temperature rise to increasing internal energy. §15.3 separately derives mean **translational** kinetic energy $\tfrac32 kT$; summing this gives $U=\tfrac32 NkT$ for a **monatomic** ideal gas. It is not a formula for every gas. §16.2 supplies the first-law accounting in [[First Law of Thermodynamics]]. State which system and which molecular model you are using; no particular question frequency or mark allocation is guaranteed.

### Cambridge 0625 — §2.1 and §2.2.2–2.2.3

The particle model, heating and internal energy, specific heat capacity and phase changes are qualitative foundations here. Supplement connects temperature rise to increasing average random kinetic energy. Monatomic-gas internal-energy equations, equipartition and statistical mechanics are enrichment; the 2026–2028 specification also does not require the quantitative latent-heat equation $Q=mL$.

### IB Physics — B.1 and B.3, both SL and HL

B.1 includes internal energy as total random kinetic plus intermolecular potential energy. **B.3 explicitly includes $U=\tfrac32 Nk_BT=\tfrac32 nRT$ for an ideal monatomic gas at both SL and HL**; it is not an HL-only result. The inspected guide does not require a diatomic equipartition derivation. B.4's further thermodynamic processes are HL; do not transfer that restriction backwards to B.3. The numbered B.1.1 etc. entries in the topic map are local grouping labels, not numbered official guide learning outcomes.

### AP Physics 2 — 9.4.A

Internal energy is the microscopic kinetic and configuration potential energy of the system. The ideal-gas model neglects intermolecular potential energy and internal structure; for a monatomic ideal gas it sums the atomic kinetic energies relative to the centre of mass. Diatomic degrees of freedom are not a stated requirement of 9.4.A. The first law and processes continue in 9.4.B; 9.3 addresses thermal transfer and equilibrium.

### Scope exclusions

The inspected current AP Physics 1 and both AP Physics C frameworks do not prescribe this thermodynamic internal-energy unit. Mechanical energy dissipation or electrical heating alone does not imply the equipartition treatment. Partition functions, quantum heat-capacity freeze-out and real-gas expansion mechanisms are enrichment for all the school courses above.

## Why Internal Energy Matters — College and Beyond

> [!info] Beyond syllabus — frozen degrees of freedom, real gases, and the partition function
> **Quantum freeze-out.** Classical equipartition predicts a *fixed* $C_V = \tfrac{f}{2}R$, but measurements show hydrogen's molar heat capacity **climbs in steps** as it warms: $\tfrac{3}{2}R$ near $50\,\text{K}$, $\tfrac{5}{2}R$ by room temperature, approaching $\tfrac{7}{2}R$ only above $\sim1000\,\text{K}$. The reason is quantum: rotational and vibrational energy levels are **quantised**, and a mode stays "frozen" — unable to absorb energy — until $kT$ grows comparable to its level spacing. Equipartition is the *high-temperature* limit. Explaining the missing heat capacity of cold solids (Einstein 1907, Debye 1912) was one of the first triumphs of quantum theory, and it runs on the same Boltzmann factor $e^{-E/kT}$ that shaped the [[Kinetic Theory and the Ideal Gas|Maxwell–Boltzmann]] distribution.
>
> **Real gases.** Restore the intermolecular forces and the potential term returns: $U = U(T, V)$, no longer temperature alone. An insulated free expansion into a vacuum conserves internal energy; a real gas may change temperature because $U$ can depend on volume. **Joule–Thomson throttling is a different process**, approximately constant in enthalpy for steady flow through a valve or porous plug under the usual no-work/no-heat assumptions. Whether throttling cools or warms a gas depends on the gas and its starting conditions; cooling is not universal. The ideal-gas $U = U(T)$ is the dilute limit where the wells are too far apart to matter.
>
> **The statistical-mechanics shortcut.** In Boltzmann's framework the internal energy is not summed molecule by molecule but extracted from a single master function, the **partition function** $Z$: $\;U = -\dfrac{\partial \ln Z}{\partial \beta}$, with $\beta = 1/kT$. Every result on this card — the $\tfrac{3}{2}kT$, the equipartition $\tfrac{1}{2}kT$ per mode, the frozen degrees of freedom — drops out of that one expression. It is the engine room behind [[Stories/Boltzmann's Tombstone|Boltzmann's]] $S = k\ln W$.

## Connections

- **Parent:** [[Kinetic Theory and the Ideal Gas]] — supplies the per-molecule energy $\langle E_k\rangle = \tfrac{3}{2}kT$ that this card totals over the whole population.
- **Prerequisites:** [[Work, Energy and Power]] (the $\tfrac{1}{2}mv^2$ kinetic energy and the energy-accounting mindset), [[Kinetic Theory and the Ideal Gas]] (temperature as molecular KE; the ideal-gas assumptions that kill the PE term).
- **Components:** the random molecular **kinetic** energy (translation + rotation + vibration, counted by degrees of freedom) and the **intermolecular potential** energy (the bond well).
- **The well's lopsidedness, made visible:** [[Thermal Expansion]] — a steep inner wall and a gentle outer slope push the average spacing outward as the energy rises; a symmetric well would give no expansion.
- **Extensions:** [[First Law of Thermodynamics]] ($\Delta U = Q + W$ — internal energy is the state function heat and work change), [[Specific Heat Capacity]] ($C_V = \tfrac{f}{2}R$ from degrees of freedom; latent heat as $\Delta E_p$) — the rest of the Thermal bay.
- **Cross-domain — mechanics:** [[Hooke's Law for Springs]] (the intermolecular well is parabolic near $r_0$, so bonds act as springs — the microscopic root of Hooke's law), [[Simple Harmonic Motion]] (atoms vibrating in a solid lattice).
- **Story partner:** [[Stories/Boltzmann's Tombstone]] — internal energy falls out of the partition function $Z$, the same statistical machinery behind $S = k\ln W$.
- **For 9702 / A-Level Physics students:** the constants ($R$, $k$, $N_A$) are on the 9702 data-and-formulae sheet; the relation $U = \tfrac{3}{2}NkT$ you apply, and the molecular model (internal energy = random KE + intermolecular PE) is bookwork you must be able to state.

## LaTeX Reference

| Symbol | LaTeX | Notes |
|--------|-------|-------|
| $U$ | `U` | Internal energy (total of molecular KE + PE) |
| $U = \tfrac{3}{2}NkT$ | `U = \tfrac{3}{2}NkT` | Monatomic ideal gas, per-molecule form |
| $U = \tfrac{3}{2}nRT$ | `U = \tfrac{3}{2}nRT` | Same, per-mole form ($Nk = nR$) |
| $\langle E_k\rangle$ | `\langle E_k \rangle` | Mean molecular kinetic energy $=\tfrac{3}{2}kT$ |
| $E_p$ | `E_p` | Intermolecular potential energy (negative when bound) |
| $\Delta U = Q + W$ | `\Delta U = Q + W` | First law; $U$ is the state function |
| $f$ | `f` | Number of (quadratic) degrees of freedom |
| $\tfrac{1}{2}kT$ | `\tfrac{1}{2}kT` | Equipartition: energy per degree of freedom |
| $r_0$ | `r_0` | Equilibrium molecular separation (bottom of the well) |
| $F = -\dfrac{dE_p}{dr}$ | `F = -\dfrac{dE_p}{dr}` | Force is the negative slope of the PE curve |
