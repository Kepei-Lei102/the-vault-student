---
chinese: 绝对值函数 (juéduìzhí hánshù) / 模函数 (mó hánshù)
aliases:
  - 绝对值函数 (juéduìzhí hánshù)
  - 模函数
prerequisites:
  - "[[Graphs of Functions]]"
  - "[[Quadratic Equations]]"
  - "[[Linear Equations (Vocab)]]"
  - "[[Linear Inequalities (Vocab)]]"
leads_to:
  - "[[Cubic Graphs]]"
  - "[[Rational Functions and Graphs]]"
tags:
  - subject/mathematics
  - domain/algebra
  - level/IGCSE-extension
  - level/A-Level
  - level/IB
  - level/AP
  - curriculum/Cambridge-0606
  - curriculum/Cambridge-9709
  - curriculum/IB-AA
  - syllabus/0606-1-4
  - syllabus/0606-4-1
  - syllabus/0606-4-2
  - syllabus/9709-2-1
  - syllabus/9709-3-1
  - syllabus/9231-1-2
  - type/deep
  - type/definition
  - notation/absolute-value
  - misconception/modulus-inequality-direction
  - misconception/modulus-equation-extraneous-roots
  - misconception/f-of-mod-x-vs-mod-of-f
  - curriculum/Cambridge-9231
  - curriculum/AP-Calculus-AB
  - curriculum/AP-Calculus-BC
  - curriculum/Edexcel-IAL
---

# Modulus Function 绝对值函数

## Definition

The **modulus** (or **absolute value**) of a real number $x$ is its distance from $0$ on the number line — always non-negative:

$$
|x| = \begin{cases} x & \text{if } x \ge 0 \\ -x & \text{if } x < 0 \end{cases}
$$

Equivalently:

$$
|x| = \sqrt{x^2}.
$$

(Both definitions agree because $\sqrt{}$ returns the *non-negative* root.) The **modulus function** is $y = |x|$ — a V-shaped graph reflecting the negative half of $y = x$ above the $x$-axis.

The sections below build the graph relationship between $y = f(x)$, $y = |f(x)|$, and $y = f(|x|)$, the two-case and squaring methods for modulus equations, and the direction-flip discipline for modulus inequalities.

### 中文锚点

从门口沿直线向东走三米，或向西走三米，你站的位置不同，离门口却一样远。带正负号的位置记着你在哪一边，绝对值只问“隔了多远”。往门口走，距离越来越小；走到门口是零，再继续穿过去，距离又开始变大。把这段路上各个位置对应的距离画出来，就是一个V形：方向可以变，距离不会因此变成负数。

---

> [!tip] Reading signpost · 阶段停靠路标
> - **IGCSE Additional & A-Level Pure (`0606` §1.4, §4.1–4.2; `9709` P2 §2.1 / P3 §3.1):** Focus on **$y = |f(x)|$** (`9709` examines linear $y = |ax + b|$; `0606` extends to quadratic, cubic, and trig $|f(x)|$), **Solving $|ax + b| = c$** (case-split and squaring), and **Modulus Inequalities**.
> - **Further Maths, Edexcel IAL & IB AA HL (`9231` FP1 §1.2; IAL P3 §1.3, FP2 §1.1; `IB AA HL` Topic 2):** Add **$y = f(|x|)$** (right-half mirror) alongside $y = |f(x)|$ and rational/polynomial modulus inequalities. (`0580` does not examine modulus functions; `AP Calculus AB/BC` uses $|x|$ for sharp-corner non-differentiability and total distance $\int |v(t)|\,dt$.)

## Properties of |x|

The defining properties — every modulus manipulation reduces to these:

| Property | Statement |
|---|---|
| Non-negativity | $\lvert x \rvert \ge 0$ always; $\lvert x \rvert = 0$ iff $x = 0$ |
| Even | $\lvert -x \rvert = \lvert x \rvert$ |
| Multiplicative | $\lvert xy \rvert = \lvert x \rvert \cdot \lvert y \rvert$ |
| Quotient | $\left\lvert \dfrac{x}{y} \right\rvert = \dfrac{\lvert x \rvert}{\lvert y \rvert}$ ($y \ne 0$) |
| Triangle inequality | $\lvert x + y \rvert \le \lvert x \rvert + \lvert y \rvert$ |
| Reverse triangle | $\bigl\lvert \lvert x \rvert - \lvert y \rvert \bigr\rvert \le \lvert x - y \rvert$ |
| **Squaring** | $\lvert x \rvert^2 = x^2$  —  the "remove the modulus" lever |

The triangle inequality is the most-cited beyond-syllabus fact — it generalises to vectors, complex numbers, and metric spaces. For 0606, the key three are: non-negativity, $|-x| = |x|$ (even), and $|x|^2 = x^2$ (squaring removes the modulus).

---

## Graph Transformations — Two Different Things

Cambridge 0606 §1.4 distinguishes between two transformations that look superficially similar but produce different graphs:

![[modulus-graph-transformations.svg]]

### $y = |f(x)|$ — reflect negative parts above the $x$-axis

Take any graph $y = f(x)$. Wherever $f(x) \ge 0$, leave it alone. Wherever $f(x) < 0$, **flip that piece across the $x$-axis** (negate the $y$-coordinate). The result is always above (or on) the $x$-axis.

**Example.** $y = x^2 - 3$ dips below the $x$-axis between $x = -\sqrt{3}$ and $x = \sqrt{3}$. The graph $y = |x^2 - 3|$ has that dip *flipped up* — it becomes an arch between the two roots, meeting the outer parabola arms at **sharp corners** at $x = \pm\sqrt{3}$ (at $x = \sqrt{3}$, the left-hand derivative from $3 - x^2$ is $-2\sqrt{3}$ whereas the right-hand derivative from $x^2 - 3$ is $+2\sqrt{3}$, so the join is continuous but **not** smooth).

**When does a zero produce a corner?** Suppose $f$ is differentiable at a root $x_0$ ($f(x_0) = 0$). If $f$ crosses the $x$-axis **transversely** ($f$ changes sign and $f'(x_0) \neq 0$), flipping the negative branch negates its gradient from $f'(x_0)$ to $-f'(x_0)$, so $y = |f(x)|$ has a **non-differentiable corner (kink)** at $x_0$. By contrast, if $f(x_0) = 0$ **and** $f'(x_0) = 0$, both one-sided slopes vanish and $|f(x)|$ stays differentiable at $x_0$ — counterexample: $f(x) = x^3$ changes sign at $x = 0$, yet $|x^3|$ has derivative $0$ from both left and right and is **smooth** at the origin.

### $y = f(|x|)$ — make it even by mirroring the right half

Take $y = f(x)$. Throw away the *left half* of the graph (everything with $x < 0$). Then **mirror** the *right half* (which lives at $x \ge 0$) across the $y$-axis to fill in $x < 0$. The result is always **even** — symmetric about the $y$-axis.

**Example.** $y = x - 1$ is a straight line. $y = |x| - 1$: keep the right-half ray $y = x - 1$ for $x \ge 0$; mirror it to give the left-half ray $y = -x - 1$ for $x < 0$. Result: a V with vertex at $(0, -1)$.

The two transformations are different operations and give different graphs in general. **Do not confuse $|f(x)|$ with $f(|x|)$** — they coincide only when $f$ is itself an even function.

---

## Solving $|ax + b| = c$ — Split Into Two Cases

For $c \ge 0$, the equation $|ax + b| = c$ has the same solutions as

$$
ax + b = c \quad \text{or} \quad ax + b = -c.
$$

(For $c < 0$: no solutions, since $|x| \ge 0$ always.)

**Worked example 1.** Solve $|2x - 5| = 7$.

*Trigger:* Single modulus equal to a positive constant $c = 7 > 0$. *Tool:* Symmetric distance split $ax + b = c$ or $ax + b = -c$.

$2x - 5 = 7 \Rightarrow x = 6$, or $2x - 5 = -7 \Rightarrow x = -1$. **Two solutions: $x = 6, -1$.**

**Worked example 2 — both sides modular.** Solve $|2x + 1| = |x - 4|$.

*Trigger:* Modulus on **both** sides ($|f(x)| = |g(x)|$), so both sides are guaranteed non-negative for every real $x$. *Tool:* Equivalence $|f| = |g| \iff f^2 - g^2 = 0$, factored immediately via difference of two squares $(f + g)(f - g) = 0$.

Squaring both sides (since $|u|^2 = u^2$):

$$(2x + 1)^2 = (x - 4)^2 \;\Longrightarrow\; (2x + 1)^2 - (x - 4)^2 = 0.$$

Difference of squares: $\bigl((2x+1) + (x-4)\bigr)\bigl((2x+1) - (x-4)\bigr) = 0$, i.e., $(3x - 3)(x + 5) = 0$. **Solutions: $x = 1, -5$.**

(The squaring trick is reusable whenever both sides of an equation are modular; it converts the equation into a polynomial equation. Always *check* the answers in the original — squaring can introduce extraneous roots, though here both work.)

> [!tip] The squaring trick extends to inequalities
> Squaring preserves the direction of an inequality **whenever both sides are non-negative** — and $|f|, |g|$ always are. So:
> $$\lvert f \rvert < \lvert g \rvert \;\;\Longleftrightarrow\;\; f^2 < g^2 \;\;\Longleftrightarrow\;\; f^2 - g^2 < 0.$$
> The same factoring as the equation case applies, but now you read the result as a *polynomial inequality* — "between roots" for $<$, "outside roots" for $>$ (the [[Quadratic Equations]] / sign-chart pattern).
>
> **Worked example.** Solve $|2x + 1| < |x - 4|$ — same $f, g$ as Example 2.
>
> Square: $(2x+1)^2 < (x-4)^2$, so $(2x+1)^2 - (x-4)^2 < 0$, factor as $(3x - 3)(x + 5) < 0$, divide out the positive constant: $(x - 1)(x + 5) < 0$. Roots are $x = 1, -5$; the parabola is below the axis *between* the roots:
> $$\boxed{-5 < x < 1.}$$
>
> The corresponding "$>$" inequality $|2x+1| > |x-4|$ has solutions $x < -5$ or $x > 1$ — *outside* the roots. The equation case ($x = 1$ or $x = -5$) is exactly the boundary between the two inequality cases. Three problems, one piece of algebra: factor the polynomial $f^2 - g^2$, then read off depending on whether you want "$<$, $=$, or $>$".
>
> **Caveat:** the squaring trick requires *both* sides to be non-negative. $|f| < g$ where $g$ could be negative is *not* equivalent to $f^2 < g^2$ — handle directly with the case-split rule from the next section.

---

## Modulus Inequalities — The Direction Trap

This is **the** failure mode in modulus problems. The two cases look symmetric but use opposite rules:

> **$|ax + b| < c$ (small modulus)** $\Longleftrightarrow$ **$-c < ax + b < c$**
> The variable is *sandwiched* between $-c$ and $c$.
>
> **$|ax + b| > c$ (large modulus)** $\Longleftrightarrow$ **$ax + b > c$ OR $ax + b < -c$**
> The variable is *outside* the interval $[-c, c]$ — solutions are *two rays*.

The geometric intuition: $|x|$ is distance from $0$. "Distance less than $c$" means inside the interval $(-c, c)$. "Distance greater than $c$" means outside, in two pieces $(-\infty, -c) \cup (c, \infty)$.

![[modulus-inequality-numberline.svg]]

**Worked example 3.** Solve $|3x - 1| < 5$.

*Trigger:* Strict "less than" modulus inequality $|ax + b| < c$ with $c = 5 > 0$ (bounded distance from $0$). *Tool:* Single sandwich compound inequality $-c < ax + b < c$.

$$-5 < 3x - 1 < 5 \;\Longrightarrow\; -4 < 3x < 6 \;\Longrightarrow\; -\dfrac{4}{3} < x < 2.$$

A single interval. ✓

**Worked example 4.** Solve $|2x + 3| \ge 7$.

*Trigger:* "Greater than or equal to" modulus inequality $|ax + b| \ge c$ with $c = 7 > 0$ (distance beyond $c$). *Tool:* Disjoint two-ray split $ax + b \ge c$ **or** $ax + b \le -c$.

$$2x + 3 \ge 7 \;\text{or}\; 2x + 3 \le -7 \;\Longrightarrow\; x \ge 2 \;\text{or}\; x \le -5.$$

Two rays. ✓ (Note the "$\le$" partner of "$\ge$" — keep the same inequality direction within each branch.)

> [!tip] Mnemonic for direction
> Underlying principle: $|u|$ is distance from $0$, so $|u| < c$ keeps $u$ inside $(-c, c)$ whereas $|u| > c$ pushes $u$ outside onto two separate rays. Memory hook sorting that principle: "$<$ becomes **b**etween (**b**ounded), $>$ becomes **b**ranches (**b**eyond)" — when ambiguous, draw a 3-second number line and fall back on distance.

---

## Modulus Equations and Inequalities Combined With Graphs

The **graphical interpretation** is often the fastest route. To solve $|f(x)| = c$ or $|f(x)| > c$:

1. Sketch $y = |f(x)|$ (using the reflect-up transformation above).
2. Draw the horizontal line $y = c$.
3. Read intersection points (for equation) or shaded $x$-regions (for inequality) directly off the sketch.

**Worked example 5 — graphical.** Solve $|x^2 - 4| = 3$.

*Trigger:* Nonlinear expression inside the modulus ($x^2 - 4$) equated to a positive constant $3$, where an unreflected parabola vs reflected arch determines how many roots appear. *Tool:* Sketch $y = |x^2 - 4|$ against $y = 3$ to count intersections first (4 intersections since $3 < 4$, the arch peak), then solve $x^2 - 4 = +3$ (outer arms) and $-(x^2 - 4) = 3$ (reflected arch).

Sketch $y = |x^2 - 4|$: parabola flipped up between $x = -2$ and $x = 2$ (arch peak at $(0, 4)$), normal parabola outside. The horizontal line $y = 3$ meets this graph at:

- $x^2 - 4 = 3$ on the outer arms: $x^2 = 7 \Rightarrow x = \pm\sqrt{7}$
- $-(x^2 - 4) = 3$ on the flipped middle: $x^2 = 1 \Rightarrow x = \pm 1$

**Four solutions: $x = \pm\sqrt{7}, \pm 1$.**

Algebraically the same answer comes from $|x^2 - 4| = 3 \Leftrightarrow x^2 - 4 = 3 \text{ or } x^2 - 4 = -3$.

---

## Common Mistakes

1. **The inequality direction trap.** $|x| < c$ is *not* "$x < c$ or $x < -c$" (which is trivially $x < c$). It's *both* $x > -c$ AND $x < c$. Conversely, $|x| > c$ is *not* $-c < x < c$ (which is the wrong direction). Mixing these up is the most common modulus error in exams.
2. **$|f(x)| \neq f(|x|)$ in general.** $|x^2 - 4|$ flips the dip up; $(|x|)^2 - 4 = x^2 - 4$ does nothing (because $x^2$ is already even). Different transformations, often different results.
3. **Forgetting the negative case for $c < 0$.** $|x| = -3$ has *no* solutions; $|x| < -3$ has *no* solutions; $|x| > -3$ is true for *all* $x$. The right-hand side's sign matters.
4. **Squaring without checking.** Squaring an equation can introduce extraneous roots. After solving via squaring, always substitute back into the *original* (modular) equation.
5. **Modulus distributing over addition.** $|x + y| \neq |x| + |y|$ in general — the triangle inequality says only $\le$. Counter-example: $|3 + (-3)| = 0 \neq 6 = |3| + |-3|$.
6. **Treating $|x| = x$ universally.** $|x| = x$ only when $x \ge 0$. For $x < 0$, $|x| = -x$ (positive). Don't drop the modulus signs without case-splitting on the sign of the inside.
7. **Sketching $y = |f(x)|$ as if $f$ itself doesn't dip below.** If $f$ has no roots in the domain, then $|f(x)| = f(x)$ — nothing changes. The transformation only does work where $f < 0$.

---

## Check your understanding

1. At $x = 0$, both $f(x) = x$ and $g(x) = x^3$ cross the $x$-axis from negative to positive. Why does $y = |x|$ have a sharp non-differentiable corner at $x = 0$, whereas $y = |x^3|$ is differentiable at $x = 0$?
   > [!success]- Check your reasoning
   > Because $f'(0) = 1 \neq 0$, reflecting the left half of $y = x$ flips the left-hand slope to $-1 \neq +1$, creating a kink. For $g(x) = x^3$, $g'(0) = 0$: the left branch $-x^3$ has derivative $-3x^2 \to 0$ as $x \to 0^-$ and the right branch $x^3$ has derivative $3x^2 \to 0$ as $x \to 0^+$, so both one-sided derivatives agree at $0$.

2. Explain without expanding why $|2x - 1| < x - 3$ **cannot** be solved simply by squaring both sides to write $(2x - 1)^2 < (x - 3)^2$. What is the solution set?
   > [!success]- Check your reasoning
   > Squaring preserves `$<$' only when **both** sides are non-negative, and $x - 3$ is negative whenever $x < 3$. Imposing $x - 3 > 0 \Rightarrow x > 3$ first, on $x > 3$ we already have $2x - 1 > 5 > 0$, so $2x - 1 < x - 3 \Rightarrow x < -2$, which contradicts $x > 3$. Hence there are **no real solutions** (whereas blind squaring gives $3x^2 + 2x - 8 < 0 \Rightarrow -2 < x < \tfrac{4}{3}$, every point of which makes $x - 3 < 0$!).

3. For $f(x) = 2x - 4$, state the vertex coordinates of $y = |f(x)|$ and of $y = f(|x|)$.
   > [!success]- Check your reasoning
   > - $y = |2x - 4|$ reflects the negative part across the $x$-axis, so its V-vertex sits at the root **$(2, 0)$**.
   > - $y = 2|x| - 4$ keeps the right half ($x \ge 0$) and mirrors it across the $y$-axis, so its V-vertex sits on the $y$-axis at **$(0, -4)$**.

---

## Exam Notes

### Cambridge 0606

**Syllabus refs:** §1.4 (relationship between $y = f(x)$ and $y = |f(x)|$ for linear, quadratic, cubic, and trig $f$), §4.1 (solve modulus equations), §4.2 (solve modulus inequalities). Representative tasks:

- "Sketch $y = |2x - 1|$" — the V-graph
- "Solve $|3x + 2| = 5$" — two-case algebra
- "Solve $|x - 4| < 6$" — sandwich form
- "Find the values of $x$ for which $|x^2 - 1| > 3$" — graphical or algebraic
- Combined with [[Trigonometric Graphs]]: "Sketch $y = |\sin x|$ for $0 \le x \le 2\pi$" (positive lobes stay; negative lobes reflect up — produces a row of arches with kinks at $x = 0, \pi, 2\pi$).

### Cambridge 9709 (P2 §2.1 and P3 §3.1)

Named in the algebra row of both papers: understand the meaning of $\lvert x\rvert$, sketch the graph of $y = \lvert ax + b\rvert$, and use relations such as $\lvert a\rvert = \lvert b\rvert \Leftrightarrow a^2 = b^2$ and $\lvert x - a\rvert < b \Leftrightarrow a - b < x < a + b$ when solving equations and inequalities of the forms $\lvert ax + b\rvert = c$, $\lvert ax + b\rvert = \lvert cx + d\rvert$, $\lvert ax + b\rvert > c$, $\lvert ax + b\rvert < c$, and $\lvert ax + b\rvert < \lvert cx + d\rvert$ (Paper 3 §3.1 adds the quadratic-or-linear-partner case such as $\lvert ax + b\rvert = cx + d$, where checking candidate roots against $cx + d \ge 0$ is essential).

### Cambridge 9231 (FP1 §1.2)

The Further board wants the *graph relatives*: given $y = f(x)$, sketch $y = \lvert f(x)\rvert$ and $y = f(\lvert x\rvert)$ for rational and cubic $f$ — the reflect-the-negative-parts and mirror-the-right-half moves, worked on real papers in [[Rational Functions and Graphs]].

### Edexcel IAL (P3 §1.3; FP2 §1.1)

P3 §1.3 covers the modulus function together with combinations of transformations including $y = \lvert f(x)\rvert$ and $y = f(\lvert x\rvert)$; FP2 §1.1 uses modulus inside algebraic and graphical inequalities alongside rational functions — where squaring requires verifying that both sides are non-negative.

### IB Mathematics: Analysis and Approaches (HL Topic 2 & Topic 1)

At **AA HL**, Topic 2 includes sketching both $y = \lvert f(x)\rvert$ and $y = f(\lvert x\rvert)$ from $y = f(x)$ and solving modulus equations and inequalities graphically or analytically (AA SL does not examine $y = f(\lvert x\rvert)$ or algebraic modulus-inequality manipulation).

### AP Calculus AB & BC

AP Calculus treats $\lvert x\rvert$ and $\lvert f(x)\rvert$ as piecewise functions to test one-sided limits, continuity without differentiability at sharp corners ($f'(x_0) \neq 0$ at a zero), net displacement $\int_a^b v(t)\,dt$ versus total distance travelled $\int_a^b \lvert v(t)\rvert\,dt$, and (in BC) absolute convergence $\sum \lvert a_n\rvert$; standalone modulus-equation drills belong to precalculus background.

### Beyond the rows & where it is *not* examined

$\lvert x - a\rvert < \epsilon$ is the language of *limits and convergence* (introductory analysis) — see [[Limit]]. **Not examined** in Cambridge IGCSE `0580`, OxAQA `9260`, or Cambridge `9709` Paper 1 (AS Pure 1).

---

## Connections

- **Prerequisite:** [[Graphs of Functions]] — the $y = af(b(x-c))+d$ transformation framework extended here to modulus reflections
- **Prerequisite:** [[Quadratic Equations]] — the squaring trick for $|f| = |g|$ produces a polynomial equation
- **Prerequisite:** [[Linear Equations (Vocab)]] and [[Linear Inequalities (Vocab)]] — the linear cases of modulus problems
- **Sibling:** [[Sketching Curves (Vocab)|Sketching Curves]] — modulus is one of the standard transformations students sketch
- **Application:** [[Trigonometric Graphs]] — $y = |\sin x|$ is a 0606 staple modulus-of-trig sketching question
- **Application:** *limits* (A-Level / IB / AP) — $|x - a| < \epsilon$ is the formal definition of "$x$ is close to $a$"; "convergence to a limit" is a modulus-inequality statement
- **Application:** *physics* — magnitude of a vector $|\mathbf{v}|$ uses the modulus generalisation $|\mathbf{v}| = \sqrt{\mathbf{v}\cdot\mathbf{v}}$
- **Application:** *signal processing* — the *amplitude* of a complex signal $z(t) = a + bi$ is $|z| = \sqrt{a^2 + b^2}$ — direct modulus on $\mathbb{C}$
- **Beyond high school:** *metric spaces* — $|x - y|$ is the standard distance metric on $\mathbb{R}$; abstracting "$|\cdot|$" gives normed vector spaces; the triangle inequality is the defining axiom of every distance metric

---

## LaTeX Reference

| Symbol | LaTeX | Notes |
|--------|-------|-------|
| $\lvert x \rvert$ | `\lvert x \rvert` | absolute value (preferred over `|x|` to avoid markdown-table column-pipe collisions) |
| $\sqrt{x^2}$ | `\sqrt{x^2}` | square-root form |
| $\lvert ax+b \rvert = c$ | `\lvert ax+b \rvert = c` | modulus equation |
| $\lvert ax+b \rvert < c$ | `\lvert ax+b \rvert < c` | sandwich-form inequality |
| $\lvert x + y \rvert \le \lvert x \rvert + \lvert y \rvert$ | `\lvert x + y \rvert \le \lvert x \rvert + \lvert y \rvert` | triangle inequality |
