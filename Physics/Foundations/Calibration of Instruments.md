---
chinese: 仪器校准 (yíqì xiàozhǔn)
aliases:
  - 仪器校准
prerequisites:
  - "[[Accuracy vs Precision]]"
  - "[[Physical Quantities and Units]]"
  - "[[Repeated Measurements]]"
  - "[[Upper and Lower Bounds]]"
leads_to:
  - "[[Significant Figures]]"
  - "[[Planning an Experiment]]"
  - "[[Recording and Analysing Experimental Data]]"
teach_together:
  - "[[Temperature and Thermometry]]"
tags:
  - subject/physics
  - subject/mathematics
  - domain/experimental-physics
  - domain/measurement
  - domain/metrology
  - domain/foundations
  - level/A-Level
  - level/IB
  - level/AP
  - level/IGCSE
  - curriculum/Cambridge-9702
  - curriculum/Cambridge-0625
  - curriculum/IB-Physics
  - curriculum/AP-Physics-1
  - curriculum/AP-Physics-2
  - curriculum/AP-Physics-C-Mechanics
  - curriculum/AP-Physics-C-EM
  - syllabus/9702-1-3
  - syllabus/0625-P4
  - syllabus/0625-P6
  - type/deep
  - type/definition
  - notation/zero-error
  - notation/correction-factor
  - misconception/calibration-equals-averaging
  - misconception/calibrate-once-forever
  - misconception/standard-mass-is-exact
  - misconception/precision-implies-accuracy
---

# Calibration of Instruments 仪器校准

## Hunter trace — Hubble's first light, April 1990

The Hubble Space Telescope launched on **24 April 1990** carrying a $2.4\text{-m}$ Zerodur primary mirror whose surface Perkin-Elmer had polished between December 1978 and May 1981 (inside an Optical Telescope Assembly programme whose cost climbed past $\$400\text{ million}$) to an extraordinary root-mean-square *smoothness* near $10~\text{nm}$ — smoother, scaled to the Earth's diameter, than hills a few centimetres tall. The entire astronomy community held its breath through commissioning.

The first images came back **blurred**.

Stars were not points; more than $80\%$ of a star's light spilled out of its central core into a wide fuzzy halo that no refocusing could cure. The telescope had textbook **spherical aberration**: marginal rays from the primary mirror's outer edge focused roughly **$38\text{–}43~\text{mm}$** ($\approx 4~\text{cm}$) further along the $f/24$ Cassegrain optical axis than paraxial rays near the centre. By November 1990 the Allen Commission (*NASA TM-103325*) had the full post-mortem. The mirror had *not* been ground sloppily. It had been polished — smoothly, methodically, reproducibly — **to the wrong conic figure**, **too flat at the outer perimeter by $2.2~\mu\text{m}$** (about one-fiftieth the width of a human hair). Nanometre smoothness paired with a micrometre figure bias: extreme precision, catastrophic inaccuracy.

How does a $2.2~\mu\text{m}$ bias enter a mirror checked by laser interferometry? Perkin-Elmer's certified primary test rig was a **reflective null corrector (RNC)** whose two spherical mirrors and small field lens were supposed to cancel the designed hyperbolic figure so a perfect mirror produced straight interference fringes. During 1981 setup of the RNC, technicians spaced the field lens from the lower mirror using a precision invar **metering rod** whose rounded tip sat behind a black-painted end cap pierced by a small central aperture for an interferometer laser beam. **A tiny flake of black coating had chipped off the cap near the aperture.** The alignment laser reflected off the shiny bare cap surface instead of passing through the hole to the rod end, setting the field-lens spacing **$1.3~\text{mm}$ too long**.

**Every subsequent interferometric test of the primary mirror measured against that $1.3~\text{mm}$ assembly offset.** Opticians polished glass off the outer zone again and again until the RNC fringes looked dead straight — faithfully carving the null corrector's error into the mirror.

Worse: Perkin-Elmer *did* test the mirror with two simpler optical checks — an **inverse null corrector** during initial figuring and an earlier **refractive null corrector (RvNC)** after final polishing in May 1981 — and **both showed spherical aberration**. Because only the RNC had been certified for final acceptance while the simpler refractive rigs were uncalibrated for certification, management dismissed those warnings as defects of the simpler instruments instead of investigating why they disagreed. **The most precise instrument was trusted without an independent cross-check**, and its 1981 setup bias flew to orbit in 1990.

The orbital repair arrived three and a half years later. In **December 1993 (STS-61, Servicing Mission 1)**, spacewalking astronauts installed **WFPC2** (built with internal corrective relay optics) and **COSTAR** (the Corrective Optics Space Telescope Axial Replacement, deploying tiny compensating mirrors ahead of Hubble's axial instruments) — a servicing mission and hardware effort costing roughly $\$600\text{–}700\text{ million}$, after three years of degraded prime observations.

The lesson is unforgiving and permanent. **Repeating the same biased measurement does not by itself reveal a calibration error**, because the instrument doing the repeating is the instrument carrying the offset. A thousand interferograms through the same mis-spaced null corrector all reported perfection. Only a check from *outside* that instrument's closed loop — a traceable independent reference or investigated cross-check — can expose the bias.

## Definition

**Calibration** establishes, under specified conditions, the relationship between values with measurement uncertainties provided by **measurement standards** and corresponding **indications** (with their associated uncertainties), and then uses that information to obtain a measurement result from an indication ([International Vocabulary of Metrology, VIM 2.39](https://jcgm.bipm.org/vim/en/2.39.html)). **Adjustment** physically or electronically alters the instrument (e.g. turning a zero screw or updating an internal gain trim); it is a separate step and must be followed by a fresh calibration check.

A complete calibration record states the reference standards, environmental conditions, range covered, indication-to-reference relation, and combined uncertainties. A certificate documents performance *at the time and conditions tested*, not permanent immunity against later drift. Comparing two uncharacterised instruments shows whether they agree, never which one is right.

### 中文锚点

厨房秤放上标着一百克的标准砝码，却显示九十五克，以后每次都加五克就行了吗？先别急，再换几个不同质量的砝码试试：它可能总少五克，也可能放得越多，偏得越多。校准就是拿可信的参考来比较，摸清仪器的读数究竟怎样对应实际量值、这个对应关系有多可靠。查清它怎么偏，和动手把它调准，是两件事；多称几遍，也不能自动把偏差称没。

---

### Key Vocabulary · 术语对照

| English | 中文 | Core distinction |
|---|---|---|
| Calibration | 校准 (xiàozhǔn) | Characterising indication vs traceable reference + uncertainty |
| Adjustment | 调整 / 调零 (tiáozhěng) | Physically/electronically changing the instrument (distinct from calibration) |
| Metrological traceability | 计量溯源性 (jìliàng sùyuánxìng) | Unbroken chain of documented calibrations back to SI definitions |
| Reference standard | 参考标准 (cānkǎo biāozhǔn) | Standard of known value and stated certificate uncertainty |
| Zero error | 零点误差 (língdiǎn wùchā) | Non-zero indication at zero input (additive offset) |
| Gain / span error | 增益 / 量程误差 | Proportional slope error across the working range |

> [!tip] Reading signpost · 阶段停靠路标
> - **IGCSE (`0625`) & school lab starter:** focus on **Zero-error correction** and why averaging does not remove bias.
> - **AS / A-Level (`9702`), IB & AP practicals:** master **Two-point calibration** (offset vs gain model), the **Worked example**, and why unmeasured local boiling water is not an automatic $100~^\circ\text{C}$ standard.
> - **Metrology enrichment:** read **The traceability chain** and the **2019 SI redefinition** callout to see how every bench instrument links to fixed constants of nature.

## Why repetition alone cannot establish a correction

The central measurement lesson matches [[Accuracy vs Precision]] from the *action* side: random scatter and systematic bias live on orthogonal axes. [[Repeated Measurements]] proves that under independent, zero-mean fluctuations of finite variance $\sigma^2$, averaging $N$ readings shrinks the standard uncertainty of the mean as $\sigma/\sqrt{N}$ — **while leaving a shared offset untouched**. Weighing a cylinder 100 times on a balance with an uncorrected $+0.50~\text{g}$ zero offset yields a mean that is *very precisely* $0.50~\text{g}$ too high.

Revealing or reducing systematic effects requires information outside the repeated loop: comparison against a traceable reference standard (calibration), physical reversal/differential techniques (e.g. swapping bridge arms or reversing magnetic field polarity), or a corrected physical model for environmental influences.

## The traceability chain

A school balance displaying $0.01~\text{g}$ looks authoritative. *What backs that digit?* At some point, the balance was levelled and checked against a $100.00~\text{g}$ working mass, and either adjusted or assigned a calibration correction. That working mass was calibrated against a higher-grade reference mass at an ISO/IEC 17025 accredited laboratory, whose mass standards were calibrated against a national metrology institute's primary realisation — tracing historically to the **International Prototype of the Kilogram (IPK)** in Sèvres and, since **20 May 2019** (see [[Physical Quantities and Units]] §"Beyond syllabus — the 2019 SI redefinition"), to the fixed numerical value of **Planck's constant** $h = 6.626\,070\,15 \times 10^{-34}~\mathrm{J\,s}$ (together with the defined caesium frequency $\Delta\nu_{\mathrm{Cs}}$ and speed of light $c$).

Every trustworthy measurement sits on a **metrological traceability chain**: an unbroken sequence of documented calibrations, each contributing its own stated uncertainty, linking a bench indication upward to SI base-unit definitions. Break any link — an uncalibrated Null Corrector rod, a dropped brass mass, an expired voltage reference — and every downstream reading silently inherits the break.

![[calibration-traceability-pyramid.svg]]

*The five-tier traceability hierarchy. **Traceability points upward**: each tier is calibrated against the tier above until Primary Realisations (Kibble balances for the kilogram, caesium/optical clocks for the second, Josephson and quantum-Hall arrays for electrical units) realise the exact Defining SI Constants at national metrology institutes (BIPM, NIM, NIST, NPL, PTB). **Uncertainty grows downward**: every comparison adds its own measurement uncertainty, so a school instrument at the base carries the accumulated uncertainty of every link above it plus its own bench repeatability and resolution.*

Two consequences follow directly from the pyramid:

- **Exact defining constants still require finite-uncertainty physical realisations.** Before 2019, the IPK platinum-iridium cylinder had *zero* uncertainty by definition ($1~\text{kg}$ exact by fiat) even while drifting physically against its sister copies by $\sim 50~\mu\text{g}$ over a century. Since 2019, $h$ has zero definitional uncertainty, and the drift moved out of the definition into transparent, measurable **realisation uncertainty** (for a modern Kibble balance, relative standard uncertainty $\sim 1\text{–}2 \times 10^{-8}$). No physical artefact or standard is exact.
- **Uncertainty accumulates down every link of the chain.** Each comparison combines the upstream standard's certificate uncertainty with the transfer comparison's repeatability, resolution, and environmental uncertainty (see [[Error Propagation]] §"The master rule — first-order Taylor" for worst-case bounds versus quadrature and covariance combination). Display resolution ($0.01~\text{g}$) is only one floor tile, never the whole uncertainty budget.

## Calibration in the school physics lab

The 9702 / IB / AP practical syllabi all expect students to perform routine calibration moves before recording measurements. The three that come up every exam season:

### Zero-error correction

The single most common calibration mistake at AS-level. **Always read the instrument with no load before applying it**, and either reset the zero or *record the offset and subtract it from every reading*. The instruments where this bites hardest:

- **Vernier callipers / micrometer screw gauge** — close the jaws fully and check the scale reads zero. If it reads $+0.04~\text{mm}$, every reading is $0.04~\text{mm}$ too high.
- **Top-pan balance** — press the *tare* button with the pan empty. Many balances drift over the day with temperature; re-zero before each set of weighings.
- **Voltmeter / ammeter** — with no current flowing, the needle should rest on zero. Mechanical meters often have a small adjustment screw under the dial.
- **Thermometer** — at 0 °C in an ice-water bath, a calibrated thermometer reads zero. Mercury thermometers can lose accuracy if shocked.

### Two-point calibration

A more demanding move that catches *gain* errors (the instrument reads correctly at zero but wrong at full scale). Apply two known references that span the working range and check both:

- **Vernier calipers / micrometer:** check at $0$ mm (closed jaws) and against a certified **gauge block** of known thickness, often $25.000$ mm or $50.000$ mm. If closed jaws read $+0.04$ mm and the $50.000$ mm gauge reads $50.06$ mm, both the zero AND the gain are off. Gauge blocks are the school-lab gold standard for length calibration — manufactured to traceable tolerance, often class-1 or class-2 with stated uncertainty.
- **Balance:** check at zero (no load) and at a certified $100.00~\text{g}$ mass. If the reading at the certified mass is $99.92~\text{g}$, the correction **at that load** is $+0.08~\text{g}$; do not apply it as a constant correction across the range without evidence.
- **Voltmeter:** check at $0~\text{V}$ (shorted leads) and at a known voltage reference (a calibrated standard cell or a dedicated voltage-reference chip such as the LM399 or LTZ1000, certified at the millivolt level).

> [!warning] Why "boiling water at 100 °C" is a tempting but unreliable reference
> Water boils when its saturation vapour pressure matches the surrounding pressure. At lower atmospheric pressure, it boils below 100 °C. Assigning 100 °C to an unmeasured local boiling point can build a systematic error into a thermometer's scale.
>
> A carefully prepared pure ice–water mixture near atmospheric pressure is a useful approximate 0 °C reference. Its realisation still depends on purity, preparation, immersion and heat exchange. Reference procedures and uncertainties matter.
>
> The triple point of water remains a valuable laboratory reference, but **273.16 K is no longer an exact SI definition of its thermodynamic temperature**: since 2019 the kelvin is defined through the fixed Boltzmann constant. A practical scale's assigned fixed-point value and a measured thermodynamic temperature are different concepts. [BIPM kelvin history](https://www.bipm.org/en/history-si/kelvin)

[[Temperature and Thermometry]] explains signal conversion, thermal equilibrium and response time.

### Recalibration intervals

**Calibrated does not mean calibrated forever.** Choose verification and recalibration intervals from instrument stability, use, environment, required uncertainty and reference-check history. There is no universal annual interval for every balance or thermometer. Check after damage, adjustment or suspicious drift; routine zero checks do not replace calibration across the working range.

## Worked example — calibrating a school balance

A student needs to find the density of a brass cylinder. They will weigh it on the lab's electronic balance (display resolution $0.01~\text{g}$) and measure its dimensions with vernier callipers.

- *Trigger:* Before trusting a multi-digit digital display across the working range, we must separate **additive zero offset** (pan empty) from **proportional gain/linearity error** (certified load).
- *Tool:* Two-point (or multi-point) reference check against a traceable standard mass, followed by model diagnosis before applying any correction.

**Step 1 — Zero check.** Pan empty, levelled, tare pressed. Balance reads $0.00~\text{g}$. ✓ (Zero offset within $\pm 0.005~\text{g}$ display rounding.)

**Step 2 — Reference check.** Place a certified $100.000~\text{g}$ standard mass on the pan (certificate uncertainty $\pm 0.005~\text{g}$). Balance reads $99.92~\text{g}$; on a second check with a certified $50.000~\text{g}$ mass ($\pm 0.005~\text{g}$), it reads $49.96~\text{g}$.

**Step 3 — Diagnose the model before correcting.**
- *Trigger:* Zero reads $0.00~\text{g}$, $50.000~\text{g}$ reads $-0.04~\text{g}$ low, and $100.000~\text{g}$ reads $-0.08~\text{g}$ low — the error scales in proportion to the load ($-0.08\%$), confirming a **pure gain error** rather than a constant $-0.08~\text{g}$ offset.
- *Tool:* Linear multiplicative calibration relation through zero:

$$m_{\mathrm{corrected}} = m_{\mathrm{indicated}}\frac{100.000}{99.92}.$$

For an indicated cylinder mass of $42.39~\text{g}$, this verified gain model gives $42.39 \times 1.000801 \approx 42.424~\text{g}$ before rounding ($42.42~\text{g}$). Adding a blanket $+0.08~\text{g}$ from a single-point check would have given $42.47~\text{g}$ — over-correcting by nearly five display divisions! If intermediate loads had deviated from a straight line, a multi-point calibration curve would be required.

**Step 4 — Report uncertainty honestly.** The $0.01~\text{g}$ display resolution and $\pm 0.005~\text{g}$ certificate tolerance have different meanings (quantisation step vs expanded/standard certificate uncertainty) and must be converted to a consistent footing alongside repeatability, calibration-fit residual, and air-buoyancy/drift terms before propagating via [[Error Propagation]]. If the balance is physically *adjusted* instead, re-check zero and reference loads afterward to verify the post-adjustment performance.

> [!warning] The certified mass is not exact
> Its certificate carries a non-zero uncertainty. That upstream uncertainty propagates into the final result alongside bench repeatability and resolution; calibration removes characterised bias, never all measurement uncertainty.

## Following uncertainty through a measurement

A complete measurement combines seven distinct moves:

1. **[[Physical Quantities and Units]]** — every measurement is *number × unit*, anchored to SI base definitions.
2. **[[Vectors in Physics]]** — for vector quantities, resolve along appropriate axes.
3. **[[Accuracy vs Precision]]** — *diagnose* the error behaviour: random scatter versus systematic offset.
4. **[[Error Propagation]]** — *propagate* input uncertainties through the calculation equation.
5. **[[Repeated Measurements]]** — *reduce independent random uncertainty* in the mean as $\sigma/\sqrt{N}$.
6. **Calibration of Instruments** — *characterise and correct systematic bias* against traceable references.
7. **[[Significant Figures]]** — *report* the rounded result to match the evaluated uncertainty.

Independent standard-uncertainty components combine in quadrature; correlated components require covariance terms. Once independent random scatter has been averaged down as far as practical and systematic offsets have been corrected via calibration, the **remaining combined uncertainty** is governed jointly by the **reference standard's certificate uncertainty, calibration-fit residual, instrument stability/hysteresis, finite resolution, and unmodelled environmental effects**. Lowering primary-standard uncertainties at national metrology labs (Cavendish 1798, Michelson's wavelength comparisons, the 1967 caesium-clock second, the 2019 constant-based SI) lowers the upstream reference contribution for every measurement that traces to them, though local bench technique and apparatus stability usually dominate in a school laboratory.

> [!info] Beyond syllabus — the 2019 SI redefinition as the universal calibration upgrade
> Recall from [[Physical Quantities and Units]] §"Beyond syllabus — the 2019 SI redefinition" that until **20 May 2019**, the kilogram traced back to a single physical artefact (the IPK in Sèvres) that drifted slowly against its official copies. Since 2019, all seven SI base units are defined by fixing exact numerical values of fundamental constants ($h, c, e, \Delta\nu_{\mathrm{Cs}}, k_{\mathrm{B}}, N_{\mathrm{A}}, K_{\mathrm{cd}}$). **The top of the traceability pyramid is now physical law rather than a locked metal cylinder** — any national lab with the required primary apparatus (such as a Kibble balance or optical clock) can realise SI units directly without flying artefacts to Sèvres.

## Common Mistakes

### 1. "Averaging will fix it"

Drilled in [[Accuracy vs Precision]] §3 `"Averaging fixes everything"` and [[Repeated Measurements]] §`"The systematic-error trap"`: averaging suppresses independent *random* scatter, whereas a shared bias passes straight into the mean. Calibration against a reference, reversal methods, or an improved physical model is needed to expose and correct bias.

### 2. "Calibrated once, calibrated forever"

Mechanical springs creep, voltage references age, liquid-in-glass columns separate, and balances drift with room temperature. A calibration certificate documents performance under stated conditions on a given date; verification and recalibration intervals must be chosen from stability history, usage severity, and target uncertainty, and repeated immediately after shock or adjustment.

### 3. "The certified mass is exact"

Every reference standard carries its own stated uncertainty on its certificate. Treating the reference as exact understates the combined uncertainty of every downstream result calibrated against it.

### 4. "Precise means accurate"

Hubble's mirror was polished to ~10 nm RMS smoothness yet $2.2~\mu\text{m}$ off its target figure at the rim. Tight repeatability ("all five readings agree to $0.01~\text{g}$!") says nothing about systematic offset (see [[Accuracy vs Precision]] §`"The canonical dartboard analogy"`). Only an independent reference check tests accuracy.

### 5. "Disagreement from a less-precise check can be ignored"

Hubble's institutional failure was not merely skipping a check — Perkin-Elmer's simpler refractive and inverse null correctors *did* flag spherical aberration, and the team dismissed them because the primary RNC had finer nominal precision. **When an independent coarse check disagrees with a fine primary instrument by more than the coarse check's own uncertainty, stop and investigate.** Cross-checking outside the primary instrument's calibration chain is the only defence against a precise lie.

## Check your understanding

> [!question]- Checkpoint 1 — Zero offset vs gain error
> A digital balance reads $0.00~\text{g}$ when empty and $198.40~\text{g}$ when loaded with a certified $200.00~\text{g}$ reference mass. A student adds $+1.60~\text{g}$ to an indicated brass-block reading of $50.00~\text{g}$, reporting $51.60~\text{g}$. What assumption did the student make, why is it suspect, and what single extra check settles the model?
>
> **Answer:** Adding $+1.60~\text{g}$ assumes a **constant additive offset** across all loads — yet the empty pan already read $0.00~\text{g}$, which contradicts a constant $+1.60~\text{g}$ shift! If the error is instead a **proportional gain error** ($-0.80\%$ of load), the corrected value near $50.00~\text{g}$ is $50.00 \times (200.00/198.40) \approx 50.40~\text{g}$, differing by $1.20~\text{g}$. Checking one intermediate certified mass (e.g. $50.00~\text{g}$ or $100.00~\text{g}$) distinguishes linear gain error from non-linearity.

> [!question]- Checkpoint 2 — Boiling water as a thermometer "100 °C" point
> In a physics lab in Kunming ($\sim 1890~\text{m}$ elevation, atmospheric pressure $\approx 81~\text{kPa}$), pure boiling water is near $93.8~^\circ\text{C}$. If a student marks the boiling-water level on an uncalibrated thermometer as "$100.0~^\circ\text{C}$" and the ice-bath level as "$0.0~^\circ\text{C}$", will later room-temperature readings near $25~^\circ\text{C}$ come out systematically high or low?
>
> **Answer:** **Systematically high.** A true span of only $93.8~\text{K}$ has been divided into $100$ marked degrees, so each marked degree is narrower ($0.938~\text{K}$). At a true $25.0~^\circ\text{C}$, the thermometer reads $25.0 / 0.938 \approx 26.7~^\circ\text{C}$ — a $+1.7~^\circ\text{C}$ systematic gain error baked in by an unverified reference condition.

> [!question]- Checkpoint 3 — Calibration vs adjustment
> An accredited lab tests a digital thermometer in a stirred reference bath at $37.00~^\circ\text{C}$ ($\pm 0.02~^\circ\text{C}$) and records that the thermometer indicates $37.18~^\circ\text{C}$, issuing a certificate without opening the casing. Has the thermometer been calibrated, adjusted, both, or neither?
>
> **Answer:** **Calibrated, not adjusted.** Establishing and documenting the indication-to-reference relation ($T_{\text{indicated}} - T_{\text{ref}} = +0.18~^\circ\text{C}$ at $37~^\circ\text{C}$, with associated uncertainty) *is* calibration (VIM 2.39); the user applies $-0.18~^\circ\text{C}$ mathematically around $37~^\circ\text{C}$. Physical or electronic adjustment would alter the instrument itself and require a post-adjustment calibration check.

## Exam Notes

### Cambridge 9702 — §1.3 and practical assessment

§1.3 names systematic errors (including zero errors), random errors and their effects. The practical-assessment guidance for Paper 5 explicitly includes obtaining calibration curves as a possible relevant procedural detail. Explain the reference, the comparison and the correction appropriate to the actual apparatus; naming “calibration” alone does not establish that the method works.

The syllabus does not award a universal mark for zeroing before every reading, nor a fixed mark for a memorised two-temperature sentence. Marks depend on the experiment and question. A boiling-water reference must account for pressure; simply assuming 100 °C is not generally valid.

### Cambridge 0625 — Papers 5 and 6, practical skills

The assessment guidance explicitly requires correcting for zero errors where required and identifying sources of measurement, random and systematic error. State a measured offset and apply the correct sign. Full traceability chains and certified-reference uncertainty budgets are enrichment, not separately named IGCSE outcomes. The bookkeeping map's P4/P6 labels denote practical-skill groups, not examination Paper 4/Paper 6.

### IB Physics — coursewide skills and scientific investigation

The current guide's **Tools 1: Experimental techniques** explicitly includes calibrating measuring apparatus, including sensors. Inquiry skills include considering random/systematic errors, limitations and realistic improvements. This is coursewide skills content, not invented “Theme A / PRAC.1 / PRAC.2” syllabus sections.

The scientific investigation is assessed through Research design, Data analysis, Conclusion and Evaluation. Appropriate consideration of uncertainties matters, but the rubric does not guarantee full marks for quoting a standard's uncertainty or automatically remove a band when that phrase is absent. Explain the uncertainty's actual significance to the investigation.

### AP Physics 1, 2, C: Mechanics and C: Electricity and Magnetism

The current CEDs use **Science Practice 3: Scientific Questioning and Argumentation** for experimental questions and evidence-based reasoning. “Experimental Design and Analysis” names an FRQ type, not Science Practice 3. A suitable reference/check can be part of a justified experimental method; there is no universal calibration sentence or automatic mark independent of the question.

### Boundary of these claims

Calibration is an experimental skill, not a separately examined mathematical theorem in Cambridge 0580/0606/9709/9231, IB mathematics or AP Calculus. Do not infer board-specific certification procedures or question frequencies from the metrology enrichment. Edexcel/AQA/OCR Physics placement is not mapped here; check the particular specification before attaching a paper or mark allocation.

## Connections

- **Prerequisite:** [[Accuracy vs Precision]] — defines the random-vs-systematic factorisation. Calibration checks the systematic part of the measurement; Repeated Measurements is the *technique that acts on the random axis*. Orthogonal, both required.
- **Prerequisite:** [[Physical Quantities and Units]] — every unit traces to an SI definition. The 2019 SI redefinition discussion in that prerequisite's beyond-syllabus callout is the direct setup for the traceability chain here.
- **Prerequisite:** [[Repeated Measurements]] — the companion technique on the random axis; reliable measurement requires addressing both random scatter and systematic bias.
- **At the bench:** [[Recording and Analysing Experimental Data]] — checking for zero error before reading, and why a straight-line gradient is unchanged by a pure additive offset.
- **Prerequisite:** [[Upper and Lower Bounds]] — the mathematics-side foundation for interval bounds on rounded and truncated readings.
- **Leads to:** [[Significant Figures]] — once the combined uncertainty is evaluated, reported digits must match its place value.
- **Leads to:** [[Error Propagation]] — reference-standard and calibration uncertainties enter downstream derived quantities alongside repeatability.
- **Real-world anchor (Stories):** [[The 1919 Eclipse]] — Eddington's identification of the Sobral astrographic plates as systematically compromised by thermal focus drift, and the decision to *exclude* rather than blindly average compromised plates, is the classic case study when post-hoc calibration lacks an independent reference.

## LaTeX Reference

| Symbol | LaTeX | Notes |
|---|---|---|
| $\pm$ | `\pm` | Plus-or-minus for uncertainty |
| $\Delta$ | `\Delta` | Calibration correction or offset |
| $h$ | `h` | Planck's constant — kg-anchor since 2019 |
| $\Delta\nu_{\rm Cs}$ | `\Delta\nu_{\rm Cs}` | Caesium hyperfine frequency — second-anchor since 1967 |
| $c$ | `c` | Speed of light — metre-anchor since 1983 |
| °C | `{}^\circ\mathrm{C}` | Degrees Celsius |
