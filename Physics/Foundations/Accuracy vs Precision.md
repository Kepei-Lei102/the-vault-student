---
chinese: 准确度与精确度 (zhǔnquèdù yǔ jīngquèdù)
aliases:
  - 准确度与精确度
prerequisites:
  - "[[Upper and Lower Bounds]]"
  - "[[Physical Quantities and Units]]"
leads_to:
  - "[[Significant Figures]]"
  - "[[Repeated Measurements]]"
  - "[[Calibration of Instruments]]"
  - "[[The 1919 Eclipse]]"
  - "[[Planning an Experiment]]"
teach_together:
  - "[[Error Propagation]]"
tags:
  - subject/physics
  - subject/mathematics
  - domain/experimental-physics
  - domain/measurement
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
  - syllabus/0625-P5
  - syllabus/0625-P6
  - syllabus/0625-P7
  - type/deep
  - type/definition
  - type/vocabulary
  - notation/sigma-uncertainty
  - notation/Delta
  - misconception/accuracy-equals-precision
  - misconception/more-decimals-means-more-accurate
  - misconception/averaging-removes-systematic-error
  - misconception/precision-is-instrument-specification
---

# Accuracy vs Precision 准确度与精确度

## Hunter trace — why do we need two words for one thing?

Imagine four students measure the boiling point of pure water in a sea-level lab at standard atmospheric pressure ($101.325~\text{kPa}$, where the reference boiling point is $100.0~^\circ\text{C}$). Each student takes five readings, averages them, and quotes half the range $\tfrac{1}{2}(T_{\max} - T_{\min})$ as the spread between readings:

| Student | Mean of 5 readings | Half-range spread |
|---|---|---|
| A | $100.0~^\circ\text{C}$ | $\pm 0.2~^\circ\text{C}$ |
| B | $100.1~^\circ\text{C}$ | $\pm 5.0~^\circ\text{C}$ |
| C | $98.3~^\circ\text{C}$ | $\pm 0.2~^\circ\text{C}$ |
| D | $97.0~^\circ\text{C}$ | $\pm 5.0~^\circ\text{C}$ |

Whose measurement is "best"? A is the clear winner. But how do B, C, and D fail? Each fails along a different axis:

- **B** lands near the $100.0~^\circ\text{C}$ reference *on average*, yet individual readings swing wildly across a $10~^\circ\text{C}$ span.
- **C** reproduces almost the exact same reading every time — $1.7~^\circ\text{C}$ below the sea-level reference! *(And notice why verifying the reference condition matters first: in a lab at $\sim 500~\text{m}$ elevation such as Chengdu, pure water actually boils near $98.3~^\circ\text{C}$ — there C's thermometer would be right and A's would carry a $+1.7~^\circ\text{C}$ offset!)*
- **D** is both offset on average *and* wildly scattered.

Physics separates **accuracy** and **precision** because there are *two independent failure modes* requiring *two completely different repairs*. Student B needs a more reproducible technique (better stirring, steady immersion, perpendicular eye line, or averaging more independent trials). Student C needs to **check the reference condition and calibrate the thermometer** — a steadier hand only reproduces $98.3~^\circ\text{C}$ more stubbornly.

Factoring measurement quality into these two orthogonal axes turns "there is an experimental error" from a vague excuse into an actionable diagnosis.

## Definition

At school-physics level (`Cambridge 9702` / `0625`, `IB Physics`, `AP Physics`):

- **Accuracy** (准确度 *zhǔnquèdù*) describes how close a measured value (or sample mean) is to the **true or accepted reference value**. Systematic error (bias) degrades accuracy.
- **Precision** (精确度 *jīngquèdù* / 精密度 *jīngmìdù*) describes how closely **repeated measurements under identical conditions agree with each other** — how tight the scatter is, regardless of whether that cluster sits on the true value. Random error degrades precision.

> [!info] School usage versus ISO / VIM metrology (*trueness* vs *accuracy*)
> International metrology standards (**ISO 5725** and **VIM 2.13–2.15**) draw one finer distinction that resolves a classic ambiguity in Panel 2 of the dartboard below:
> - **Trueness** (正确度 *zhèngquèdù*): closeness of the **mean of an infinite (or large) set of replicate readings** to a reference value — governed purely by **systematic error (bias)**.
> - **Precision** (精密度 *jīngmìdù*): closeness of agreement **among replicate readings** — governed by **random error**.
> - **Accuracy** (准确度 *zhǔnquèdù* in strict VIM usage): closeness of a **single measured result** to the true value — which requires *both* high trueness (small bias) *and* high precision (small scatter), because a single wild shot $5~^\circ\text{C}$ off is not accurate on its own even if five shots happen to average near $100.0~^\circ\text{C}$!
>
> School syllabuses use "accurate" where ISO/VIM says "high trueness (unbiased mean)" when classifying the four dartboards. Knowing both lets you write syllabus-exact answers without tripping over university metrology texts.

Across the two independent axes, a set of readings can be:

- **Accurate and precise** — mean on target, scatter tight.
- **Unbiased mean ("accurate" on average) but imprecise** — the sample mean lands near the reference, yet individual readings scatter widely.
- **Inaccurate (biased) but precise** — readings agree tightly on a *shifted* value; the most deceptive failure mode because repeatability masquerades as truth.
- **Inaccurate and imprecise** — shifted mean *and* wide scatter.

### The canonical dartboard analogy

Four targets, each with five shot markers and a small **hollow circle** marking the **sample mean** relative to the central `+` bullseye (reference value):

![[accuracy-vs-precision-dartboard.svg]]

Look closely at the **top-right target (`Accurate + Imprecise`)**: individual green shots scatter across two outer rings, yet their **hollow-circle mean** sits right beside the central `+` (high *trueness*, poor single-shot precision). Compare with **bottom-left (`Inaccurate + Precise`)**: all five red shots cluster tightly, pulling their hollow-circle mean far down-right from `+` along the dotted bias vector.

### 中文锚点

拿同一个一百克砝码称五次，厨房秤每次都显示九十五克。它的读数很一致，却一致地偏了：这就是“每次差不多”和“测得对不对”的区别。精密度看重复结果彼此靠不靠近，准确度看它们离可信的参考值有多远。别因为五次都一样，就更放心地相信九十五克；重复测量能让我们看清散布，却不能自动赶走那个总跟着仪器的偏差。

---

### Terminology bridge

| English | 中文 | 含义与辨析 |
|---|---|---|
| Accuracy (accurate) | 准确度 (准确) | 教学大纲：测量结果（或均值）与真值/参考值的接近程度；VIM：单次测量结果与真值的接近程度 |
| Trueness | 正确度 (zhèngquèdù) | ISO 5725 / VIM：大量重复测量**均值**与参考值的接近程度（专门对应无系统偏倚） |
| Precision (precise) | 精密度 / 精确度 | 相同条件下重复测量读数彼此靠拢的程度（受随机误差支配） |
| Systematic error | 系统误差 (xìtǒng wùchā) | 重复测量中保持恒定或按规律变化的误差分量 — 引起偏倚 |
| Random error | 随机误差 (suíjī wùchā) | 重复测量间不可预测的起伏 — 造成读数散布 |
| True / reference value | 真值 / 参考值 | 校准或比较所依据的目标量值（参考标准本身亦带不确定度） |
| Bias | 偏倚 (piānyǐ) | 系统误差的估计量（如重复测量均值减参考值） |
| Calibration vs correction | 校准 vs 修正/调零 | **校准**确定读数与参考标准的关系及不确定度；据此做**数值修正**或动手**调整仪器**是后续动作 |
| Zero error | 零点误差 (língdiǎn wùchā) | 输入为零时读数不为零 — 典型加性系统误差 |
| Parallax | 视差 (shìchā) | 视线未垂直于刻度面导致的读数偏移 |

> [!tip] Reading signpost · 阶段停靠路标
> - **IGCSE (`0625`) & AS (`9702`) core:** master the **four-panel dartboard**, **Systematic vs Random sources**, why **averaging only shrinks independent random scatter**, and **Zero-error checks**.
> - **Practical evaluation (`9702` P3/P5, `IB` IA, `AP` FRQs):** study **shrunken vs stretched scale signs**, **when reaction time cancels vs biases**, and **A worked diagnosis** (separating observed discrepancy from proven apparatus bias).

> [!warning] The everyday-English trap
> In casual English, "accurate" and "precise" are nearly synonymous — "an accurate watch" usually means "a precise watch that also keeps the right time." In Physics, **the words are technical** and **independent**, exactly as 准确 vs 精确 are kept distinct in Chinese 物理教科书. Don't import the everyday looseness.

---

## Two sources of error, two repairs

The accuracy/precision split mirrors a deeper split in *where the error came from* and *what you do about it*. Every uncertainty in a measurement has both a **systematic** component (which damages accuracy) and a **random** component (which damages precision). The two are reduced by completely different techniques.

### Systematic error — the persistent offset

A **systematic error** (系统误差) is one that affects every reading in the same way. The measurement is biased: shifted by some fixed amount, or always too high / too low by a fixed *fraction*, regardless of how many times you repeat.

**Canonical sources:**

- **Zero error / offset.** A balance reads $+0.04~\text{g}$ when empty, making every reading $0.04~\text{g}$ high. A voltmeter needle rests off zero; an uncalibrated pH probe reads $7.2$ in neutral buffer.
- **Scale / gain error (watch the sign!).** Suppose a wooden or plastic ruler shrank (or was misprinted) to **$98\%$ of true scale**, so each marked centimetre is only $0.98~\text{cm}$ long. Lay it beside a true $100.0~\text{mm}$ gauge block: *more* shrunken divisions fit along the block ($100.0 / 0.98 \approx 102.0~\text{mm}$), so every length reading comes out **$\approx 2\%$ high**! Conversely, a stretched tape whose marks sit $2\%$ too far apart reads **$\approx 2\%$ low**. Always ask *"are the ticks closer together or further apart?"* before stating the bias direction.
- **Consistent parallax.** Viewing a scale consistently from one oblique angle shifts every reading in the same direction (whereas bobbing your head randomly above and below the perpendicular produces random scatter).
- **Asymmetric reaction-time bias (when start and stop do *not* cancel!).** If you react with the *same* average human delay $\tau \approx 0.2~\text{s}$ to two sudden, unanticipated cues — pressing start late by $\tau$ *and* pressing stop late by $\tau$ — the constant delay **cancels** in $\Delta t = (t_{\text{stop}} + \tau) - (t_{\text{start}} + \tau)$, leaving only random jitter ($\sqrt{2}\,\sigma_\tau$). A systematic **reaction-time bias** appears when the two cues differ asymmetrically: for example, reacting *late* ($\tau_{\text{start}} \approx +0.2~\text{s}$) to an unexpected ball release while *anticipating* the ball crossing a visible finish line ($\tau_{\text{stop}} \approx 0~\text{s}$), which makes every recorded time systematically **short** by $\sim 0.2~\text{s}$!
- **Directional environmental drift / loading.** A resistor warmed steadily by a nearby lamp (with positive temperature coefficient) reads systematically higher than its $20~^\circ\text{C}$ value; a finite-resistance voltmeter shunting a high-resistance circuit systematically lowers the p.d. it measures.

![[systematic-error-sources.webp]]
*Five classic mechanisms of systematic bias: non-zero empty-pan indication, ruler scale disagreeing with a $100.0~\text{mm}$ reference block, oblique line-of-sight parallax, asymmetric start/stop timing delay, and lamp-induced thermal drift. Surface details differ; the structural signature is identical — **averaging repeated readings of the same setup does not remove the offset.***

**The defining feature:** *averaging alone does not remove it.* Taking 100 readings with a $+0.04~\text{g}$ zero offset leaves the sample mean $+0.04~\text{g}$ high.

**The repair — calibrate, then correct or adjust:** first **calibrate** against traceable standards (e.g. an empty pan and certified masses across the range; see [[Calibration of Instruments]]) to establish the offset or gain curve and its uncertainty; then **apply a numerical correction** to your data (subtracting a verified zero offset or multiplying by a verified scale factor) or **physically adjust/zero** the instrument and re-verify.

> [!tip] Why a zero check is the first thing you do
> Every careful experimentalist, before recording any data, takes a reading with the instrument's input *set to zero*. Balance with nothing on the pan: should read $0.00~\text{g}$. Voltmeter shorted across its own terminals: should read $0~\text{V}$. Stopwatch unstarted: ditto. Any nonzero reading is the **zero error**, and you either subtract it from every later measurement or you re-zero the instrument before continuing. This is the cheapest way to defeat the most common systematic error in any school lab.

### Random error — the irreducible spread

A **random error** (随机误差) is one that varies unpredictably from reading to reading, sometimes high and sometimes low, with no consistent direction.

**Canonical sources:**

- **Reading-the-last-digit estimation.** Vernier calipers' last vernier mark, a ruler's nearest half-millimetre, a thermometer's nearest $0.5^\circ\text{C}$ — the experimenter is *estimating* in the gap between scale marks and that estimate is noisy.
- **Reaction time spread.** Even after you've calibrated out your average reaction-time *bias*, the timing of an event still varies trial-to-trial by $\pm 0.1$–$0.2~\text{s}$ at human-finger speed.
- **Environmental jitter.** Small unpredictable air currents perturbing a pendulum; voltage fluctuations on the mains; tiny temperature drifts during a long measurement.
- **Genuine physical fluctuation.** A radioactive count rate, the brightness of an LED, the count of bubbles per second in an electrolysis cell — many real Physics quantities are *intrinsically* noisy because the underlying process is statistical (Poisson, Brownian, thermal).

> [!tip] Try it — the "perfect 1 second" challenge
> Open the stopwatch on your phone. Start it, then try to stop it at *exactly* $1.00$ seconds. Do this ten times in a row and write down each result.
>
> You will not hit $1.00$ every time. Your readings will scatter somewhere around it — probably between about $0.85$ and $1.15$ seconds, with some high and some low and no pattern as to which way the next one will go.
>
> That spread *is* random error, made by your own fingers in real time. Three things to notice:
>
> - The **scatter** of your ten readings is your reaction-time noise — the random component of every timing measurement you will ever take by hand.
> - The **mean** of the ten readings is much closer to $1.00~\text{s}$ than any single attempt was. Averaging ate the noise.
> - The mean is still not exactly $1.00$ — only as close as $\sigma / \sqrt{10}$, where $\sigma$ is your per-attempt spread (see [[Repeated Measurements]] for the $\sqrt{N}$ derivation).
>
> No instrument, no calibration, no environment — *you* are the source of the noise, and you cannot make yourself stop being noisy. You can only outvote yourself by averaging.

![[random-error-sources.webp]]
*Four faces of random scatter: interpolating between vernier/scale marks, trial-to-trial finger timing jitter, a pendulum buffeted by stray air currents, and intrinsic Poisson fluctuations in radioactive decay. When fluctuations are **statistically independent** with zero mean, averaging $N$ readings shrinks the standard uncertainty of the **mean** by $\sqrt{N}$.*

**The defining feature:** *averaging independent trials reduces the uncertainty of the mean.* If $N$ readings have independent zero-mean fluctuations of standard deviation $\sigma$, the sample mean has standard uncertainty $\sigma / \sqrt{N}$ (whilst the per-reading spread $\sigma$ itself stays $\sigma$ — see [[Repeated Measurements]]). **Independence matters:** common-mode drift or shared fluctuations across rapid consecutive readings are positively correlated and do *not* shrink as $1/\sqrt{N}$.

**The repair:** improve experimental control (light gates instead of hand timing, draught shields, perpendicular fiducial markers) to shrink $\sigma$ itself, and average $N$ genuinely independent repeats to shrink $\sigma / \sqrt{N}$.

### Quantifying spread — half-range, $s$, and $s/\sqrt{N}$

School labs and university texts quote three distinct numbers that students frequently conflate:

| Quantity | Formula | What it measures |
|---|---|---|
| **Half-range** | $\tfrac{1}{2}(x_{\max} - x_{\min})$ | Quick spread estimate across a small school set ($N = 3\text{–}5$ trials) |
| **Sample standard deviation** $s$ | $\sqrt{\tfrac{1}{N-1}\sum (x_i - \bar{x})^2}$ | Per-reading precision (spread of individual trials around $\bar{x}$) |
| **Standard error of the mean** | $s / \sqrt{N}$ | Standard uncertainty of the *average* $\bar{x}$ for $N$ independent trials |

State clearly which one you are quoting!

### The two-axis picture

| | Low random scatter (precise) | High random scatter (imprecise) |
|---|---|---|
| **Low systematic bias (high trueness)** | gold standard | mean near reference; individual readings noisy |
| **High systematic bias (low trueness)** | bias hides behind tight repeatability | shifted mean *and* wide scatter |

> [!info] Beyond syllabus — combining random and residual systematic uncertainties
> After any *known* systematic offset has been corrected, the *uncertainty* of that correction ($u_{\text{sys}}$, e.g. from the calibration certificate) combines with the random standard uncertainty of the mean ($u_{\text{rand}} = s/\sqrt{N}$) in quadrature when independent: $u_c = \sqrt{u_{\text{sys}}^2 + u_{\text{rand}}^2}$ (see [[Error Propagation]] §"The master rule — first-order Taylor"). Never fold an *uncorrected known bias* into a symmetric $\pm$ bar without correcting it first.

---

## A worked diagnosis

Real lab data never arrives stamped "systematic" or "random" — you diagnose from the table structure.

> Eight student pairs measure the spring constant $k = F/x$ of springs drawn from the same box, using the same batch of slotted "$1.00~\text{kg}$" masses. Each pair takes five extension readings and reports its mean and half-range spread:

| Pair | Mean $k$ ($\text{N m}^{-1}$) | Half-range ($\text{N m}^{-1}$) |
|---|---|---|
| 1 | $48.2$ | $\pm 0.3$ |
| 2 | $48.5$ | $\pm 0.4$ |
| 3 | $48.1$ | $\pm 0.2$ |
| 4 | $47.9$ | $\pm 0.3$ |
| 5 | $48.4$ | $\pm 0.3$ |
| 6 | $48.0$ | $\pm 0.4$ |
| 7 | $48.3$ | $\pm 0.3$ |
| 8 | $48.2$ | $\pm 0.4$ |

The box label quotes a nominal spring constant of $\;\boxed{50.0~\text{N m}^{-1}}\;$.

- *Trigger:* Tight internal spreads ($\pm 0.2\text{–}0.4~\text{N m}^{-1}$) and tight inter-pair agreement ($47.9\text{–}48.5~\text{N m}^{-1}$), yet **all eight pairs sit ~3.6% below the nominal box value**.
- *Tool:* Two-axis diagnosis (precision vs discrepancy from nominal) + common-mode check before claiming apparatus bias.

**Step 1 — Diagnose precision versus offset.** Both within-pair repeatability and across-pair reproducibility are high ($\bar{k} = 48.2~\text{N m}^{-1}$), ruling out random scatter as the explanation for the $1.8~\text{N m}^{-1}$ gap below $50.0~\text{N m}^{-1}$. Pooling all $40$ readings shrinks *independent* reading noise, yet **common-mode effects shared by all eight pairs** (the same slotted-mass batch, the same spring batch, the same setup instructions) are $100\%$ correlated across pairs and stay locked at $48.2~\text{N m}^{-1}$.

**Step 2 — Distinguish *observed discrepancy from a nominal label* from *proven measurement bias*.** A box stamped "$50.0~\text{N m}^{-1}$" is a **manufacturer's nominal value** (school springs commonly carry $\pm 5\text{–}10\%$ manufacturing tolerance), *not* a traceable primary standard! Four distinct hypotheses could produce $\bar{k} = 48.2~\text{N m}^{-1}$:
1. **Unstretched-length / hook zero offset:** measuring total length or including hook slack in $x$ makes $x$ systematically too large, biasing $k = F/x$ low.
2. **Overweight slotted masses:** if the nominal "$1.00~\text{kg}$" mass stack is actually $1.04~\text{kg}$, computing $F = (1.00)g$ while the spring stretches under $(1.04)g$ biases $k$ about $4\%$ low.
3. **Non-Hookean regime:** loading near the elastic limit softens the effective secant stiffness (see [[Stress, Strain and Young Modulus]]).
4. **Off-nominal springs (no measurement bias at all!):** the measurements are accurate and the batch of springs genuinely has $k \approx 48.2~\text{N m}^{-1}$!

**Step 3 — Targeted verification plan.** Weigh the slotted mass on a calibrated balance (tests #2), measure $\Delta F / \Delta x$ from the gradient across several smaller loads rather than $F/x$ from a single load (eliminates #1's zero offset and tests #3's linearity — see [[Recording and Analysing Experimental Data]]), and check the ruler against a steel reference rule. Only after those checks can you state how much of the $1.8~\text{N m}^{-1}$ gap was measurement bias versus genuine spring manufacturing offset.

---

## Check your understanding

> [!question]- Checkpoint 1 — Shrunken vs stretched tape measure
> An old cloth tape measure has **stretched uniformly by $3\%$** over years of tension, so its marked "$1.00~\text{m}$" point actually sits at $1.03~\text{m}$ from the zero end. When you measure a table whose true length is $2.06~\text{m}$, what does the tape indicate, and is this a random error, an additive zero error, or a proportional systematic bias?
>
> **Answer:** Each marked metre spans $1.03~\text{m}$ of real length, so $2.06~\text{m} / 1.03 = \mathbf{2.00~\text{m}}$: the reading is **systematically low by $\approx 3\%$** (proportional gain/scale bias, not random error and not a constant zero offset — at $0~\text{m}$ the offset is zero, while at $4.12~\text{m}$ it reads $4.00~\text{m}$).

> [!question]- Checkpoint 2 — Does reaction time always cause systematic bias?
> Student X starts a stopwatch when a teacher unexpectedly claps at the start of a race and stops it when the teacher unexpectedly blows a whistle at the end. Student Y drops a ball with one hand while pressing start, and stops the watch as they watch the ball hit the floor. Compare how human reaction time enters X's and Y's measurements.
>
> **Answer:** For **Student X**, both cues are sudden and unanticipated: reacting late by a similar average delay $\tau \approx 0.2~\text{s}$ at *both* start and stop largely **cancels the systematic offset** in $t_{\text{stop}} - t_{\text{start}}$, leaving random reaction-time scatter ($\pm \sqrt{2}\,\sigma_\tau$). For **Student Y**, self-initiating the drop and visually *anticipating* floor impact creates an **asymmetric** start/stop timing offset (a systematic bias *in addition* to trial-to-trial scatter).

> [!question]- Checkpoint 3 — Panel B on the dartboard (`Accurate + Imprecise`)
> Five readings of a resistor give $94, 106, 98, 105, 97~\Omega$ (mean $100.0~\Omega$, calibrated reference $100.0~\Omega$). Why do school exams call this set "accurate but imprecise," whereas an ISO/VIM metrologist calls it "high trueness, low precision, poor single-reading accuracy"?
>
> **Answer:** Because the **sample mean** ($100.0~\Omega$) sits right on the reference value (high ISO *trueness*, which school syllabuses call *accuracy*), while individual readings scatter by $\pm 6~\Omega$ (low *precision* — so any *single* reading such as $106~\Omega$ is $6\%$ off the true value and therefore has poor single-reading accuracy in strict VIM usage).

---

## Common misconceptions

### 1. "More decimal places means more accurate"

**The mistake:** A student writes $g = 9.81245~\text{m s}^{-2}$ from a calculator display and considers it "more accurate" than $g = 9.8~\text{m s}^{-2}$.

**Why it's wrong:** Decimal places encode **precision** of the *recording*, not accuracy of the *measurement*. If the measurement was made with a $\pm 0.1~\text{m s}^{-2}$ instrument, then $9.81245$ is just $9.8$ with four nonsense digits attached — *not* a better answer. Writing four extra digits implies you measured to four extra decimals, which is a false claim about your apparatus.

**Fix:** Always round the final answer to match the precision of your uncertainty. If $\Delta g = 0.1$, then $g = 9.8 \pm 0.1$ (not $9.81245 \pm 0.1$). See [[Significant Figures]] for the rounding rules — the central one is "the uncertainty governs the digits you are allowed to print."

### 2. "Accuracy and precision are the same thing"

**The mistake:** Using the words interchangeably; describing a precise-but-biased measurement as "accurate" because it has tight scatter; or interpreting "high precision" as "true value."

**Why it's wrong:** They are independent axes — the dartboard makes this visible. A precise inaccurate measurement is the most dangerous failure mode in experimental physics because the tight scatter masquerades as quality control: "look how reproducible we are!" — while the cluster sits a finger-width to the left of the bullseye.

**Fix:** Insist on *two numbers* when reporting a measurement: the mean (with uncertainty from scatter, addressing precision) *and* a comment about any unaddressed systematic source (addressing accuracy). "$T = 100.1 \pm 0.2~^\circ\text{C}$, no calibration correction applied" is a complete report; "$T = 100.1~^\circ\text{C}$" alone is not.

### 3. "Averaging fixes everything"

**The mistake:** "The reading was noisy, so I took 100 measurements and averaged. Now my answer is much more accurate."

**Why it's wrong:** Averaging reduces *random* error by a factor of $\sqrt{N}$. It does **nothing** to systematic error — every reading carries the same bias, so the mean carries the bias too. Take 100 readings on an instrument with a $+5\%$ calibration error and the mean is *also* $+5\%$ off, no matter how many readings you took.

**Fix:** Teach the diagnosis loop. Before averaging more, ask "what would averaging fix, and what would it not?" If the suspect is systematic (calibration, zero error, persistent parallax), no amount of averaging helps — you must calibrate or change apparatus.

### 4. "Precision is whatever the instrument's spec sheet says"

**The mistake:** "The vernier calipers are $\pm 0.02~\text{mm}$, so my measurement is precise to $0.02~\text{mm}$." A common companion mistake: assuming the manufacturer's quoted *resolution* is the same as the *uncertainty* in your reading.

**Why it's wrong:** The spec sheet gives a *best case* — assuming a perfectly steady hand, no parallax, no thermal expansion, no operator estimation. Your *actual* precision is whatever the **scatter of your own repeated readings** says it is. Five readings spanning $0.4~\text{mm}$ have $\pm 0.2~\text{mm}$ precision regardless of the instrument's spec being $\pm 0.02~\text{mm}$. The gap between the two is "operator + setup precision," and it usually dominates the instrument precision in school labs.

**Fix:** Always do at least 3–5 repeats and let the scatter of *your* readings define *your* precision. Quote the instrument resolution only as a sanity check: identical rounded readings can show zero observed scatter even though finite resolution still limits the measurement.

---

## Exam Notes

### Cambridge 9702 — §1.3 and practical skills

The 2028–30 syllabus explicitly distinguishes precision from accuracy and requires explanation of systematic errors (including zero errors) and random errors. Classify a source from its mechanism: a persistent offset can bias repeated results, whereas trial-to-trial variation contributes scatter. A timing procedure can contain both.

Practical evaluation asks for limitations and justified improvements. Connect an improvement to the actual cause; calibration can correct a characterised bias, and averaging independent readings can reduce random uncertainty in the mean. Neither is a universal repair. There is no prescribed every-session question or fixed four-suggestion mark pattern.

### IB Physics — first assessment 2025

The coursewide inquiry skills under **Concluding and evaluating** include assessing accuracy, precision, reliability and validity, and identifying sources and impacts of random and systematic errors. “PRAC.2” is a local mapping label, not an official Tools 1 subtopic.

The scientific investigation requires evaluation of methodological weaknesses/limitations and explained improvements. Discuss their effects in the particular investigation; the guide does not assign an automatic fixed penalty for omitting a named error category. A discrepancy from an accepted value suggests something to investigate, not proof that the reference is exact or the apparatus is solely responsible.

### AP Physics 1 / 2 / C: Mechanics / C: Electricity and Magnetism

The current CEDs use **Science Practice 3: Scientific Questioning and Argumentation** for experimental procedures, evidence and justification. Students should identify limitations, explain how they affect results and propose useful changes. Detailed uncertainty propagation is a separate matter; do not assume a fixed random-versus-systematic sub-question or universal mark penalty.

### Cambridge 0625 — practical assessment

The 2026–28 syllabus provides measurement-language definitions for consistent use during the course and says those definitions are not directly tested. Practical skills include appropriate precision, anomalies, sources of measurement/random/systematic error and justified improvements. The supplied **±10%** comparison convention applies to that comparison guidance; it is not the uncertainty of every instrument.

**Not a required calculation here:** estimating a numerical “accuracy score” from the dartboard, or applying a universal statistical formula to every practical. Explain the measurement mechanism and use the method requested by the question.

---

## Connections

- **Parent:** [[Upper and Lower Bounds]] — the IGCSE interval bookkeeping for rounding and truncation bounds.
- **Sibling:** [[Error Propagation]] — once input uncertainties (from random repeatability, resolution, or residual calibration uncertainty) have been evaluated, propagation tracks them through downstream formulas.
- **Component:** [[Repeated Measurements]] — proves why independent random fluctuations in the mean shrink as $\sigma / \sqrt{N}$ while shared bias survives.
- **Component:** [[Calibration of Instruments]] — characterises systematic offsets and scale errors against traceable standards so they can be corrected or adjusted.
- **Application:** [[Significant Figures]] — matches printed decimal places to the evaluated measurement uncertainty.
- **Application — Stats bridge:** [[Averages and Spread|Standard Deviation]] — replaces visual cluster judgments with $s$ (per-reading spread) versus half-range.
- **Cross-domain (Maths):** [[Discrete Random Variables|Mean and Variance]] — models a single reading as $X = x_{\text{true}} + b + \varepsilon$, where $b = E(X) - x_{\text{true}}$ is systematic bias and $\sqrt{\operatorname{Var}(\varepsilon)} = \sigma$ is random scatter.

---

## LaTeX Reference

| Symbol | LaTeX | Notes |
|---|---|---|
| $\sigma,\; s$ | `\sigma,\; s` | Population / sample standard deviation — per-reading spread (precision). |
| $s / \sqrt{N}$ | `s / \sqrt{N}` | Standard uncertainty of the mean across $N$ independent readings. |
| $\tfrac{1}{2}(x_{\max}-x_{\min})$ | `\tfrac{1}{2}(x_{\max}-x_{\min})` | Half-range — quick spread estimate for small school sets ($N = 3\text{–}5$). |
| $\Delta x$ | `\Delta x` | Absolute uncertainty in $x$ (state whether half-range bound or standard uncertainty). |
| $\bar{x}$ | `\bar{x}` | Sample mean of repeated readings. |
| $x_{\text{true}}$ | `x_{\text{true}}` | True or reference value. |
| $^\circ\text{C}$ | `^\circ\text{C}` | Degree Celsius (`^\circ`, not `\degree`). |
