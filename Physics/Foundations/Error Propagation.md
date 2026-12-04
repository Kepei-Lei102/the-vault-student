---
chinese: 误差传播 (wùchā chuánbō)
aliases:
  - Error Analysis
  - 误差传播
prerequisites:
  - "[[Chain Rule]]"
  - "[[Product Rule]]"
  - "[[Power Rule]]"
  - "[[Logarithms]]"
  - "[[Differentiation]]"
  - "[[Upper and Lower Bounds]]"
  - "[[Physical Quantities and Units]]"
leads_to:
  - "[[Significant Figures]]"
  - "[[Recording and Analysing Experimental Data]]"
  - "[[The 1919 Eclipse]]"
  - "[[Repeated Measurements]]"
  - "[[Density and Pressure]]"
teach_together:
  - "[[Accuracy vs Precision]]"
tags:
  - subject/physics
  - subject/mathematics
  - domain/experimental-physics
  - domain/measurement
  - domain/calculus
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
  - type/deep
  - type/theorem
  - type/proof
  - notation/Delta
  - notation/derivative
  - notation/ln
  - misconception/percentage-equals-absolute
  - misconception/errors-subtract-when-quantities-subtract
  - misconception/significant-figures-are-uncertainty
---

# Error Propagation 误差传播

## Hunter trace — why does a 5% radius give ~15% in volume?

You measure a steel ball-bearing with vernier calipers. The radius reads $r = 6.00~\text{mm}$, with an uncertainty of $\pm 0.30~\text{mm}$ — **5%**. You compute the volume,

$$V = \tfrac{4}{3}\pi r^3 \approx 905~\text{mm}^3.$$

How uncertain is that volume? A naive guess says "still $5\%$, cubing is just arithmetic." Checking the exact upper and lower bounds ($6.30^3 / 6.00^3 = 1.05^3 = 1.157625$, or $+15.76\%$; and $5.70^3 / 6.00^3 = 0.95^3 = 0.857375$, or $-14.26\%$) shows the spread has jumped to right around **15%** — *three* times the percentage uncertainty in $r$ to first order! Why does the exponent $3$ step down in front as a multiplier?

That "three" is the exponent in $r^3$ differentiated in disguise. Every standard school propagation rule — *absolute uncertainties add for sums and differences, fractional uncertainties add for products and quotients, exponents multiply fractional uncertainties for powers* — falls out of **first-order Taylor linearisation** (and, for products and powers of positive quantities, one clean application of the **chain rule to $\ln\lvert z\rvert$**).

## Definition

When a derived quantity $z = f(x_1, x_2, \dots, x_n)$ is calculated from input quantities $x_1, x_2, \dots, x_n$ carrying non-negative uncertainties $\Delta x_1, \Delta x_2, \dots, \Delta x_n$, **uncertainty propagation** (traditionally called **error propagation**) determines the resulting uncertainty $\Delta z$ in $z$.

> [!important] Error versus uncertainty — two distinct concepts
> In metrology (VIM / GUM), **measurement error** ($x_{\text{measured}} - x_{\text{true}}$) is the *signed discrepancy* of a particular reading from the true value — ordinarily unknowable, and capable of being positive or negative. **Measurement uncertainty** ($\Delta x \ge 0$ or standard uncertainty $u(x) \ge 0$) is an *unsigned parameter* characterising the dispersion or interval of values reasonably attributed to the measurand after any known systematic corrections have been applied.
> - A **known signed offset** $\delta x_i$ (prior to correction) shifts $z$ with sign: $\delta z \approx \sum_i \frac{\partial f}{\partial x_i}\delta x_i$.
> - **Uncertainties** have unknown sign and **never subtract** under worst-case or independent propagation, regardless of whether they arose from random repeatability, finite instrument resolution, or residual calibration/reference uncertainty.

### 中文锚点

买地板前，你量了房间的长和宽，再相乘算面积。可卷尺没拉得完全笔直，读数也只能估到某一格，两个长度都不是钉死的数。如果长和宽都比实际多量了一点，算出来的面积就会被两边一起推大。计算器能报出一长串小数，却不能替你把房间量得更准。误差传播关心的就是：起初那一点拿不准，经过计算后，会让答案有多拿不准。

---

> [!tip] Reading signpost · 阶段停靠路标
> - **Cambridge `9702` & `IB Physics` core toolkit:** master **Rules 1–3** (worst-case addition of absolute uncertainties for $x \pm y$, fractional/percentage uncertainties for $xy$ and $x/y$, and $\lvert n\rvert\,\Delta x/\lvert x\rvert$ for $x^n$) plus **Worked examples 1 & 2**.
> - **Calculus connection (`Chain Rule` / `Logarithms`):** read **The master rule** and **Logarithmic differentiation** to derive all three rules in two lines instead of memorising a list.
> - **University & research lab horizon:** compare the **worst-case bound** against **quadrature + covariance** for standard uncertainties $u_c(z)$.

## The master rule — first-order Taylor

If $z = f(x)$ is differentiable at $x$ with $f'(x) \neq 0$, then a small perturbation $\delta x$ with $\lvert \delta x\rvert \le \Delta x$ produces a first-order change bounded by the linear approximation:

$$\boxed{\; \Delta z \approx \lvert f'(x) \rvert \, \Delta x \;}$$

This applies the [[Chain Rule]] ($\delta z \approx f'(x)\,\delta x$) and takes magnitudes so both upward and downward excursions are bounded. Linearisation is accurate whenever higher-order curvature terms are negligible compared with the linear term — specifically $\tfrac{1}{2}\lvert f''(x)\rvert (\Delta x)^2 \ll \lvert f'(x)\rvert \Delta x$ (for power laws away from zero, this reduces to small fractional uncertainty $\Delta x / \lvert x\rvert \ll 1$, typically $1\text{–}10\%$; near $x = 0$ or near a stationary point $f'(x) = 0$ such as $\cos\theta$ at $\theta = 0$, the quadratic term $\tfrac{1}{2}\lvert f''(x)\rvert (\Delta x)^2$ takes over!).

For a multivariable function $z = f(x_1, x_2, \dots, x_n)$, taking every input to its worst-case sign simultaneously gives the **first-order maximum bound**:

$$\Delta z \approx \sum_{i=1}^{n} \left\lvert \dfrac{\partial f}{\partial x_i} \right\rvert \Delta x_i.$$

The modulus bars do crucial work: even when $\partial f/\partial x_i < 0$, an uncertain input $x_i \pm \Delta x_i$ can deviate downward to push $z$ upward, so worst-case contributions **always add**.

> [!tip] Bound convention versus standard-uncertainty (quadrature) convention
> - **First-order worst-case bound (school default in Cambridge `9702` and `IB Physics` algebraic rules):** treats $\Delta x_i$ as maximum half-interval bounds and adds $\lvert \partial f/\partial x_i\rvert \Delta x_i$ linearly:
>   $$\Delta z_{\text{bound}} \approx \sum_{i=1}^n \left\lvert \frac{\partial f}{\partial x_i}\right\rvert \Delta x_i.$$
> - **Combined standard uncertainty (GUM / university & research labs):** treats $u(x_i)$ as one-standard-deviation ($1\sigma$) uncertainties. Because independent random fluctuations rarely peak in the same direction simultaneously, **uncorrelated** standard uncertainties combine **in quadrature**:
>   $$u_c(z) \approx \sqrt{\sum_{i=1}^n \left(\frac{\partial f}{\partial x_i}\right)^2 u(x_i)^2}.$$
> - **Correlated inputs:** if two inputs share a common source (e.g. two voltages measured against the *same* uncalibrated reference, or $z = x - x = 0$), covariance terms $+2\sum_{i<j}\frac{\partial f}{\partial x_i}\frac{\partial f}{\partial x_j}\operatorname{cov}(x_i, x_j)$ enter under the square root. Never mix half-range bounds and $1\sigma$ standard uncertainties in the same formula without converting to one convention.

That single relation $\Delta z \approx \sum \lvert \partial f/\partial x_i\rvert \Delta x_i$ is the **master rule** for school worst-case propagation. All three syllabus rules follow immediately.

---

## Rule 1 — Sum / difference: absolute errors add

If $z = x + y$ or $z = x - y$, then $\partial z / \partial x = \pm 1$ and $\partial z / \partial y = \pm 1$, so taking absolute values:

$$\boxed{\; \Delta z = \Delta x + \Delta y \;} \qquad \text{(for } z = x \pm y\text{)}$$

**Absolute errors add — in both cases.** The minus sign in $z = x - y$ does not propagate to the error: $y$ could have been measured too high *or* too low, and so could $x$, so in the worst case the difference $x - y$ is wrong by the sum of both spreads.

> [!warning] Sums and differences are democratic
> $z = 100.0 \pm 0.2$ minus $y = 99.5 \pm 0.3$ gives $z - y = 0.5 \pm 0.5$. The absolute uncertainty is tiny, but as a **percentage** it is 100% — the difference of two nearly-equal numbers loses precision catastrophically. This is the lab origin of "**catastrophic cancellation**" in [[Floating-Point Representation|Numerical Precision]] — and the reason Physics avoids designing measurements that need a small difference of two large numbers (subtract column heights of a manometer ✗, measure the height difference directly ✓).

### When this is the only rule you need

Anything purely additive: total length = sum of segment lengths; total mass = container + contents; current at a node ($I_1 = I_2 + I_3$); displacement = final position $-$ initial position.

---

## Rule 2 — Product / quotient: percentage errors add

For $z = xy$ with non-zero $x$ and $y$, the multivariable master rule gives

$$\Delta z \approx \lvert y\rvert\,\Delta x + \lvert x\rvert\,\Delta y.$$

Divide both sides by $\lvert z\rvert = \lvert x\rvert\lvert y\rvert$:

$$\dfrac{\Delta z}{\lvert z\rvert} \approx \dfrac{\lvert y\rvert\,\Delta x}{\lvert x\rvert\lvert y\rvert} + \dfrac{\lvert x\rvert\,\Delta y}{\lvert x\rvert\lvert y\rvert} = \dfrac{\Delta x}{\lvert x\rvert} + \dfrac{\Delta y}{\lvert y\rvert}.$$

When $x, y > 0$ (as for positive physical magnitudes such as length, mass, or Kelvin temperature), the modulus bars drop cleanly:

$$\boxed{\; \dfrac{\Delta z}{\lvert z\rvert} \approx \dfrac{\Delta x}{\lvert x\rvert} + \dfrac{\Delta y}{\lvert y\rvert} \;} \qquad \text{(for } z = xy \text{ or } z = x/y,\; x,y \neq 0\text{)}$$

**Fractional (and percentage) uncertainties add to first order.** Quotients $z = x/y$ give the identical result because $\lvert \partial(x/y)/\partial y\rvert \Delta y = (\lvert x\rvert/y^2)\Delta y$, which divides by $\lvert x/y\rvert$ to leave $\Delta y/\lvert y\rvert$. Geometrically, for $x, y > 0$, this is the [[Product Rule]] rectangle: two thin edge strips $y\,\Delta x$ and $x\,\Delta y$ keep first-order width while the tiny corner $\Delta x\,\Delta y$ is second order.

### The shortcut: logarithmic differentiation

For positive quantities $x > 0, y > 0$ (or for any non-zero $x, y \neq 0$ by taking $\ln\lvert z\rvert = \ln\lvert x\rvert + \ln\lvert y\rvert$), logarithms generalise instantaneously to products, quotients, and arbitrary powers. Take natural logs of $z = xy$ ($x, y > 0$):

$$\ln z = \ln x + \ln y.$$

Differentiate using $\dfrac{d}{du}(\ln u) = \dfrac{1}{u}$ on $u > 0$ (see [[Logarithms]] §"Natural log $\ln$ and calculus"):

$$\dfrac{dz}{z} = \dfrac{dx}{x} + \dfrac{dy}{y}.$$

Linearise small excursions and take worst-case magnitudes:

$$\dfrac{\Delta z}{z} \approx \dfrac{\Delta x}{x} + \dfrac{\Delta y}{y}.$$

For $z = x/y$ ($x, y > 0$), $\ln z = \ln x - \ln y$ produces a minus sign in $dz/z = dx/x - dy/y$, which the worst-case magnitude convention turns into $+$: **percentage uncertainties still add** (assuming $x$ and $y$ are independent quantities — never rewrite $x^2/x$ as a two-variable quotient before simplifying to $x$!).

The deeper reason logarithms fit multiplication so cleanly: **logs turn products of positive numbers into sums**, and $d(\ln\lvert z\rvert) = dz/z$ *is* the signed fractional change in $z$.

---

## Rule 3 — Power: exponent multiplies percentage error

For $z = x^n$ with $x > 0$ (or $x \neq 0$ where $x^n$ is defined, taking $\ln\lvert z\rvert = n\ln\lvert x\rvert$):

$$\ln\lvert z\rvert = n \ln\lvert x\rvert \quad\Longrightarrow\quad \dfrac{dz}{z} = n \, \dfrac{dx}{x}.$$

Taking magnitudes gives the first-order power rule:

$$\boxed{\; \dfrac{\Delta z}{\lvert z\rvert} \approx \lvert n \rvert \, \dfrac{\Delta x}{\lvert x\rvert} \;} \qquad \text{(for } z = x^n,\; x \neq 0\text{)}$$

**The magnitude of the exponent multiplies the percentage uncertainty.** That resolves the ball-bearing puzzle: $V = \tfrac{4}{3}\pi r^3$ has $n = 3$ and exact prefactor $\tfrac{4}{3}\pi$, so to first order $\Delta V / V \approx 3\,\Delta r / r = 3 \times 5\% = 15\%$.

![[error-propagation-amplification.svg]]

The rule holds for any real exponent $n \neq 0$ on $x > 0$ — integer, fractional, or negative:

- $V \propto r^3$: $5\%$ in $r \to 15\%$ in $V$ (cube, $\lvert n\rvert = 3$)
- $A \propto r^2$: $5\%$ in $r \to 10\%$ in $A$ (square, $\lvert n\rvert = 2$)
- $T \propto L^{1/2}$ for a simple pendulum: $4\%$ in $L \to 2\%$ in $T$ (square root **halves** percentage uncertainty, $\lvert n\rvert = \tfrac{1}{2}$)
- $E_{\mathrm{k}} = \tfrac{1}{2}mv^2$ at fixed $m$: $5\%$ in $v \to 10\%$ in $E_{\mathrm{k}}$
- $R \propto L^{-1}$: $5\%$ in $L \to 5\%$ in $R$ (reciprocal flips sign of $dz/z$, but $\lvert -1\rvert = 1$)

---

## The unifier — monomial power laws

General differentiable functions such as $z = \sin x$, $z = e^x$, or $z = \sqrt{1+x^2}$ always obey the master rule $\Delta z \approx \lvert f'(x)\rvert\Delta x$ (with $\Delta x$ in **radians** whenever differentiating trigonometric functions!). Syllabus formula sheets highlight Rules 1–3 because most school lab equations are **monomials** (power laws):

> [!info] Why does the syllabus single these out?
> For any formula of the form
>
> $$z = k\, x_1^{a_1}\, x_2^{a_2}\, \cdots \, x_n^{a_n} \qquad (k \neq 0,\; x_i > 0,\text{ distinct independent inputs } x_i),$$
>
> taking $\ln\lvert z\rvert = \ln\lvert k\rvert + \sum_i a_i \ln x_i$ and differentiating gives one unified first-order worst-case line:
>
> $$\dfrac{\Delta z}{\lvert z\rvert} \approx \lvert a_1 \rvert \dfrac{\Delta x_1}{x_1} + \lvert a_2 \rvert \dfrac{\Delta x_2}{x_2} + \cdots + \lvert a_n \rvert \dfrac{\Delta x_n}{x_n}.$$
>
> Exact mathematical constants ($k = 2\pi$, $\tfrac{4}{3}\pi$, $\tfrac{1}{2}$) have $\Delta k = 0$ and drop out completely. Simplify repeated variables *first* (e.g. write $x^3/x = x^2$, never $3\,\Delta x/x + \Delta x/x = 4\,\Delta x/x$!).

---

## Worked example 1 — Sphere volume (the hunter trace, resolved)

> A steel ball-bearing has radius $r = 6.00 \pm 0.30~\text{mm}$ measured with vernier calipers. Find the first-order percentage uncertainty and absolute uncertainty in its volume $V = \tfrac{4}{3}\pi r^3$.

- *Trigger:* Single positive variable raised to a power ($r^3$) multiplied by an exact constant ($\tfrac{4}{3}\pi$).
- *Tool:* Rule 3 (monomial logarithmic differentiation), $\Delta V / V \approx 3\,\Delta r / r$.

**Step 1 — Fractional uncertainty in $r$:**
$$\dfrac{\Delta r}{r} = \dfrac{0.30}{6.00} = 0.050 = 5.0\%.$$

**Step 2 — Propagate through $r^3$:**
$$\dfrac{\Delta V}{V} \approx 3\,\dfrac{\Delta r}{r} = 3 \times 5.0\% = 15\%.$$

**Step 3 — Convert to absolute uncertainty and round consistently:**
$$V = \tfrac{4}{3}\pi (6.00)^3 \approx 904.8~\text{mm}^3, \qquad \Delta V \approx 0.15 \times 904.8 \approx 136~\text{mm}^3.$$
Rounding $\Delta V$ to one (or at most two) significant figures and matching decimal places gives $V = (9.0 \pm 1.4) \times 10^2~\text{mm}^3$ (or $(9 \pm 1)\times 10^2~\text{mm}^3$).

> [!warning] Exact bounds versus first-order 15%: both quadratic *and* cubic terms
> Expand $(1 \pm \delta)^3$ exactly for $\delta = \Delta r / r = 0.05$:
> $$(1 \pm \delta)^3 = 1 \pm 3\delta + 3\delta^2 \pm \delta^3.$$
> - Linear (first-order) term: $\pm 3\delta = \pm 0.150000$ ($\pm 15.00\%$)
> - Quadratic term: $+3\delta^2 = +0.007500$ ($+0.75\%$, asymmetric — pushes both bounds upward!)
> - Cubic remainder: $\pm \delta^3 = \pm 0.000125$ ($\pm 0.0125\%$)
>
> Summing all three gives the exact upper bound $1.05^3 = 1.157625$ (**$+15.7625\%$**) and exact lower bound $0.95^3 = 0.857375$ (**$-14.2625\%$**). At $\delta = 5\%$, first-order linearisation ($\pm 15\%$) agrees within $0.8\text{ percentage points}$; at $\delta = 30\%$, $1.30^3 - 1 = +119.7\%$ versus $3 \times 30\% = 90\%$, so when fractional uncertainties are large you must evaluate exact upper/lower bounds via [[Upper and Lower Bounds]] rather than linearising.

---

## Worked example 2 — Pendulum period and measuring $g$

> A simple pendulum's small-angle period is $T = 2\pi \sqrt{L/g}$. Suppose $L = 1.000 \pm 0.005~\text{m}$ (a $0.50\%$ setup uncertainty when locating the pivot and bob centre of mass with a $1~\text{mm}$-division metre rule) and $g$ is treated as known. Find the percentage uncertainty in $T$.

- *Trigger:* Monomial square root $T \propto L^{1/2}$ with exact constant $2\pi/\sqrt{g}$.
- *Tool:* Rule 3 with fractional exponent $n = \tfrac{1}{2}$.

$$\ln T = \ln(2\pi) + \tfrac{1}{2}\ln L - \tfrac{1}{2}\ln g \quad\Longrightarrow\quad \dfrac{\Delta T}{T} \approx \tfrac{1}{2}\,\dfrac{\Delta L}{L} = \tfrac{1}{2} \times 0.50\% = 0.25\%.$$

A fractional exponent $\lvert n\rvert < 1$ **compresses** percentage uncertainty. Rearranging the same pendulum to measure $g$ flips that exponent into a $T^2$ penalty:

> [!info] Inverted — timing resolution versus human reaction time when measuring $g$
> Solving $g = 4\pi^2 L / T^2$ gives the first-order worst-case bound
>
> $$\dfrac{\Delta g}{g} \approx \dfrac{\Delta L}{L} + 2\,\dfrac{\Delta T}{T}.$$
>
> **Watch the classic stopwatch trap:** a handheld digital stopwatch *displays* to $0.01~\text{s}$, but human start/stop **reaction-time uncertainty is typically $\pm 0.1\text{–}0.3~\text{s}$** ($10\text{–}30\times$ larger than display resolution!). Timing a *single* $2.0~\text{s}$ swing with $\pm 0.2~\text{s}$ hand-timing jitter gives $\Delta T/T \approx 10\%$ and $2\,\Delta T/T \approx 20\%$, ruining the experiment.
>
> Timing **$N = 20$ complete oscillations in one continuous run** ($20T \approx 40.1 \pm 0.2~\text{s}$) spreads that single start/stop reaction uncertainty across $20$ periods, shrinking $\Delta T / T = \Delta(20T)/(20T)$ to $\approx 0.5\%$ (see [[Repeated Measurements]] §"Two techniques students confuse") — so $\Delta g / g \approx 0.5\% + 2(0.5\%) = 1.5\%$ by hand, or $\approx 0.7\%$ when a light gate reduces $\Delta T/T$ to $\sim 0.1\%$.

---

## Common misconceptions

### 1. "Errors subtract when quantities subtract"

**The mistake:** $z = x - y$, so $\Delta z = \Delta x - \Delta y$.

**Why it's wrong:** The error bars $\Delta x$ and $\Delta y$ are *worst-case unsigned bounds*. The real measurement could be biased high or low in either direction. The worst case for $z = x - y$ is when $x$ is biased *high* by $\Delta x$ and $y$ is biased *low* by $\Delta y$ (or vice versa), making the difference off by $\Delta x + \Delta y$, not $\Delta x - \Delta y$.

**Fix:** Teach the rule as "errors **never cancel** when combined by the worst-case bound — they only ever add." The minus signs in $z = x - y$ live in the *value* of $z$, not in $\Delta z$.

### 2. "Percentage error and absolute error are interchangeable"

**The mistake:** Adding a percentage uncertainty to an absolute uncertainty, or applying Rule 1 (absolute add) to a quotient.

**Why it's wrong:** Rule 1 is for sums; Rule 2 is for products. They use *different units of error* — absolute (with the same units as the quantity) versus dimensionless ratio (percentage). Mixing them gives nonsense like "$5~\text{m} + 3\%$."

**Fix:** Before combining errors, always convert to the *form the rule expects*: sums → absolute; products → percentage. The first move in any error-propagation problem is "is the top-level operation a sum/difference (absolute) or a product/quotient/power (percentage)?"

### 3. "Significant figures *are* the uncertainty"

**The mistake:** "$L = 1.23~\text{m}$ has two decimal places, so its uncertainty must be $\Delta L = 0.005~\text{m}$."

**Why it's wrong:** Significant figures are chosen *downstream* of evaluating uncertainty; you cannot invert significant figures to deduce actual experimental uncertainty. Both $1.23 \pm 0.01~\text{m}$ and $1.23 \pm 0.04~\text{m}$ (where wobble or fiducial alignment dominates a $1~\text{mm}$ scale) are *properly* rounded to two decimal places matching $\Delta L$'s place value, yet their uncertainties differ by a factor of four — and both are far larger than $\pm 0.005~\text{m}$! Inferring $\pm$ half the last digit only bounds *rounding* of a table entry when no experimental information is given.

**Fix:** Evaluate $\Delta x$ explicitly from the apparatus, procedure, and repeat scatter, carry unrounded intermediate values through propagation, and at the very end round $\Delta z$ to $1$ (occasionally $2$) significant figures and round $z$ to the **same decimal place** (see [[Significant Figures]]).

### 4. "Cubing the error gives the error in the cube"

**The mistake:** "Volume $= r^3$, so $\Delta V = (\Delta r)^3$."

**Why it's wrong:** That cubes the small excursion $\Delta r$ (leaving only the tiny $\delta^3$ corner of the cube!) and throws away the three large face slabs $3r^2\Delta r$. Dividing $\Delta V \approx 3r^2\Delta r$ by $V = r^3$ gives $\Delta V / V \approx 3\,\Delta r / r$: **the exponent multiplies the fractional uncertainty, not the absolute uncertainty.**

---

## Check your understanding

> [!question]- Checkpoint 1 — Mixed operations (difference inside a quotient)
> A wire's extension is $e = L_2 - L_1$, where $L_1 = 50.0 \pm 0.1~\text{cm}$ and $L_2 = 50.8 \pm 0.1~\text{cm}$, under tension $F = 12.0 \pm 0.3~\text{N}$. Using worst-case bounds, find the percentage uncertainty in $k = F/e$.
>
> **Answer:** Do the subtraction **first** in absolute units (Rule 1): $e = 50.8 - 50.0 = 0.8~\text{cm}$ with $\Delta e = 0.1 + 0.1 = 0.2~\text{cm}$, which is a huge **$25\%$** percentage uncertainty ($\Delta e / e = 0.2/0.8 = 0.25$)! Now apply Rule 2 to the quotient $k = F/e$: $\Delta k / k \approx \Delta F / F + \Delta e / e = (0.3/12.0) + 0.25 = 2.5\% + 25\% = 27.5\%$ ($\approx 28\%$). Notice how subtracting two nearly equal lengths dominates the entire budget.

> [!question]- Checkpoint 2 — Diameter vs radius in $A = \pi d^2 / 4$
> You measure a wire's diameter with a micrometer as $d = 0.40 \pm 0.01~\text{mm}$ ($2.5\%$). If you halve $d$ to get $r = 0.200 \pm 0.005~\text{mm}$, does using $A = \pi r^2$ give a smaller percentage uncertainty in $A$ than $A = \pi d^2 / 4$?
>
> **Answer:** **No — both give $5.0\%$.** Halving $d$ halves *both* $d$ and $\Delta d$, leaving the fractional uncertainty unchanged ($\Delta r / r = 0.005 / 0.200 = 2.5\% = \Delta d / d$), and the exact factor $\tfrac{1}{4}$ has zero uncertainty. Hence $\Delta A / A \approx 2(2.5\%) = 5.0\%$ either way.

> [!question]- Checkpoint 3 — Repeated variable trap
> Suppose $z = x^2 / (x + y)$ with $x = 3.0 \pm 0.3$ and $y = 1.0 \pm 0.1$ (independent). Why does applying Rule 2 + Rule 1 naively as $2(\Delta x/x) + (\Delta x + \Delta y)/(x + y) = 20\% + 10\% = 30\%$ overestimate the worst-case first-order bound?
>
> **Answer:** Because the **same** $x$ appears in both numerator and denominator, $x$ cannot simultaneously deviate upward in $x^2$ and downward in $(x + y)$! Using the master rule directly gives $\partial z/\partial x = x(x + 2y)/(x + y)^2 = 3(5)/16 = 15/16$ and $\partial z/\partial y = -x^2/(x + y)^2 = -9/16$ around $z = 9/4 = 2.25$, so $\Delta z \approx \tfrac{15}{16}(0.3) + \tfrac{9}{16}(0.1) = 0.3375$, or $\Delta z / z = 0.3375 / 2.25 = \mathbf{15\%}$ — half the naive $30\%$! Always differentiate with respect to each *independent* input once.

---

## Exam Notes

### Cambridge 9702 — §1.3 and practical skills

The 2028–30 syllabus explicitly requires assessment of uncertainty in a derived quantity by simple addition of absolute or percentage uncertainties. For sums/differences, combine absolute uncertainties; for products/quotients, combine percentage contributions; a power multiplies the first-order percentage contribution by the magnitude of its exponent. Convert back to absolute uncertainty when requested, and report compatible precision.

Practical analysis also includes uncertainties in measurements and graphical results; gradient uncertainty connects to [[Recording and Analysing Experimental Data|Linearisation for Lab Analysis]]. The syllabus does not guarantee a particular question or mark allocation in every paper. Quadrature and covariance are extensions beyond the specified simple-addition treatment.

### IB Physics — first assessment 2025

The coursewide **Skills in the study of physics → Processing uncertainties** section explicitly includes propagation through addition, subtraction, multiplication, division and powers; absolute, fractional and percentage forms; appropriate precision; and maximum/minimum gradients and intercept uncertainties. These are practical and data-analysis skills, not a numbered “PRAC.2” syllabus topic or a subtopic within Tools 1.

Apply the stated measurement assumptions and distinguish a propagated estimate from a statistical confidence interval. The first-order derivations provide the reason for the rules; the detailed statistical treatment below is enrichment.

### AP Physics 1 / 2 / C: Mechanics / C: Electricity and Magnetism

The current CEDs place experimental reasoning under **Science Practice 3: Scientific Questioning and Argumentation**, alongside representation and mathematical skills. Students should identify sources of uncertainty, explain their effects, improve a procedure and judge the evidence supporting a conclusion.

Do not treat Cambridge's three formal propagation rules as a prescribed AP rule set. The AP Physics 2 CED explicitly says detailed error analysis is unnecessary for its exam while encouraging reasoned estimates of percent error or percent difference where appropriate. Such comparisons are not the same as propagating measurement uncertainty. The calculus and quadrature treatment is useful enrichment for these courses, not a guaranteed free-response calculation requirement.

### Cambridge 0625 — practical assessment

The 2026–28 syllabus requires appropriate measurement precision and comparisons allowing for experimental accuracy. In its comparison guidance it assumes **±10%** at this level; that is not a universal uncertainty assigned to every instrument or result.

**Not prescribed:** the formal sum/product/power propagation rules. There is no separate requirement to learn only the sum rule. Use the practical measurement and evaluation guidance for 0625; the algebraic propagation treatment extends beyond that scope.

---

## Connections

- **Parent:** [[Upper and Lower Bounds]] — the IGCSE-Maths formalisation of "what's the worst the answer could be." Error propagation is the calculus-flavoured version of bounds for continuous functions.
- **Master rule:** [[Chain Rule]] — the first-order Taylor identity $\Delta z \approx \lvert f'(x) \rvert \Delta x$ *is* the chain rule applied to the chain $\Delta x \to \Delta z$.
- **Engine for products:** [[Product Rule]] — the geometric origin of $\Delta(xy) \approx y\,\Delta x + x\,\Delta y$ is the product-rule rectangle.
- **Engine for powers:** [[Power Rule]] — the rule $\Delta z / z = n \, \Delta x / x$ for $z = x^n$ is a power-rule derivative divided through by $z$, equivalently the logarithmic-differentiation move.
- **Algebraic tool:** [[Logarithms]] — the reason the percentage-error rules look so clean is that $\dfrac{d(\ln z)}{dz} = \dfrac{1}{z}$, so $d(\ln z) = dz/z$ literally *is* the fractional change in $z$. Logs turn products into sums; that's why percentage errors add.
- **Sibling:** [[Accuracy vs Precision]] — diagnoses where errors and uncertainties originate (systematic bias vs random scatter), whereas propagation maps *any* evaluated input uncertainties (repeatability, finite resolution, or residual calibration/reference uncertainty) through $z = f(x_1,\dots,x_n)$.
- **Extension:** [[Recording and Analysing Experimental Data|Linearisation for Lab Analysis]] — when a relationship is tested across many data points, plotting a linearised graph lets gradient and intercept uncertainties be evaluated from worst-fit lines or regression.
- **Companion on the random axis:** [[Repeated Measurements]] — derives variance additivity ($\operatorname{Var}(X+Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)$ for independent variables), explaining both why independent standard uncertainties combine in quadrature and why averaging $N$ independent readings shrinks random uncertainty of the mean by $\sqrt{N}$.
- **Cross-domain (Calculus):** [[Tangents and Normals]] — the tangent-line approximation $f(x + \delta x) \approx f(x) + f'(x)\delta x$ is the geometric face of first-order Taylor propagation.
- **For `9702` students:** [[MF19 Reference (9709)]] covers mathematics formulas; **`9702` prints no error-propagation formulas on its data sheet**, so derive Rules 1–3 on the fly from $\Delta z \approx \sum\lvert\partial f/\partial x_i\rvert\Delta x_i$ and $\ln\lvert z\rvert$.

---

## LaTeX Reference

| Symbol | LaTeX | Notes |
|---|---|---|
| $\Delta x$ | `\Delta x` | Absolute uncertainty in $x$ — same units as $x$. |
| $\dfrac{\Delta x}{x}$ | `\dfrac{\Delta x}{x}` | Fractional / percentage uncertainty — dimensionless. Multiply by 100 to read as a percent. |
| $\lvert n \rvert$ | `\lvert n \rvert` | Absolute value — must use `\lvert / \rvert` inside table cells (literal `|` breaks the row). |
| $f'(x)$ | `f'(x)` | Derivative for the master rule $\Delta z \approx \lvert f'(x) \rvert \Delta x$. |
| $\dfrac{\partial f}{\partial x_i}$ | `\dfrac{\partial f}{\partial x_i}` | Partial derivative — for the multivariable propagation formula. |
| $\ln z = \cdots$ | `\ln z` | Natural log for the logarithmic-differentiation trick. Always typeset $\ln$ with a backslash (`\ln`), not as the letters l-n. |
| $\propto$ | `\propto` | "Is proportional to" — for power-law scaling claims like $V \propto r^3$. |
| $\sqrt{\sum (\cdots)^2}$ | `\sqrt{\sum (\cdots)^2}` | Quadrature sum — beyond-syllabus for school but standard in university. |
