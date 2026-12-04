---
chinese: 无理根式 (wúlǐ gēnshì)
aliases:
  - 无理根式
prerequisites:
  - "[[Powers and Roots (Vocab)]]"
  - "[[Laws of Indices]]"
  - "[[Factors and Multiples (Vocab)]]"
  - "[[Prime Factorisation (Vocab)]]"
  - "[[Fractions (Vocab)]]"
  - "[[Number Sets (Vocab)]]"
  - "[[Pythagoras Theorem]]"
leads_to:
  - "[[Completing the Square]]"
  - "[[Trigonometric Ratios]]"
  - "[[Algebraic Proof]]"
  - "[[Logic]]"
  - "[[Euler's Number]]"
  - "[[Exact Trigonometric Values]]"
  - "[[Heptadecagon]]"
  - "[[Quadratic Equations]]"
  - "[[Sine and Cosine Rules]]"
tags:
  - subject/mathematics
  - domain/number
  - domain/algebra
  - level/IGCSE
  - level/pre-IB
  - level/pre-AP
  - curriculum/OxAQA-9260
  - curriculum/Cambridge-0580
  - curriculum/Cambridge-0606
  - curriculum/Cambridge-9709
  - syllabus/9260-N7
  - syllabus/9260-N7-Ext
  - syllabus/0580-E1-18
  - type/definition
  - type/proof
  - notation/surd
  - notation/fractional-index
  - misconception/surd-approximation
  - misconception/rationalising
  - type/deep
---

# Surds 无理根式

## Definition

A **surd** (无理根式) is a root that cannot be simplified to a rational number. In other words, it's a root that stays irrational.

$$\sqrt{2}, \quad \sqrt{3}, \quad \sqrt[3]{5}, \quad 3\sqrt{7} \qquad \text{are all surds}$$

$$\sqrt{4} = 2, \quad \sqrt[3]{27} = 3, \quad \sqrt{0.25} = 0.5 \qquad \text{are NOT surds (they simplify to rationals)}$$

A surd is an **exact value**. Writing $\sqrt{2}$ is exact; writing $1.414$ is an approximation. Exams often say *"Give your answer in surd form"* — this means: leave the root symbol in your answer, do not use a decimal.

### 中文锚点

拿一张桌上最常见的 A4 纸，把长边折半，折出来的小长方形跟原来那张纸高矮胖瘦一模一样。要想折半之后长宽比丝毫不变，长边除以短边就必须严格等于 $\sqrt{2}$。如果造纸厂嫌根号麻烦，随手按 $1.414$ 去裁，每折一次比例就会歪掉一点；而保留 $\sqrt{2}$ 这样的无理根式，就是把这份精确的几何关系原封不动地留到最后——等算面积时两个 $\sqrt{2}$ 相乘，又能干脆利落地还原成整整齐齐的 $2$，中间一丁点舍入误差都不会攒下来。

> [!info] Why "surd"? — A story of translation
> The ancient Greeks discovered that $\sqrt{2}$ could not be expressed as a ratio of integers — the legend says Hippasus was drowned at sea for revealing this (probably apocryphal, but a great story). Greek mathematicians called these numbers *alogos* (ἄλογος, "without ratio" or "speechless"). Arabic scholars translated this as *asamm* (أصم, "deaf" or "mute"). When European scholars later translated the Arabic texts into Latin, they used *surdus* ("deaf") — and the English word **surd** stuck. So a surd is literally a number that "refuses to speak" as a clean fraction — a 2,500-year-old metaphor passed through three languages.

---

## §1 Simplifying Surds

### The key rule: $\sqrt{ab} = \sqrt{a} \times \sqrt{b} \quad (a \ge 0,\ b \ge 0)$

> **WHY:** This is Law 4 of indices in disguise for non-negative reals: $\sqrt{ab} = (ab)^{1/2} = a^{1/2} \cdot b^{1/2} = \sqrt{a} \cdot \sqrt{b}$. *(Both $a$ and $b$ must be $\ge 0$; applying this rule to negative numbers produces a famous sign fallacy in [[Complex Numbers]].)*

To **simplify** a surd, factor out the largest perfect square:

$$\sqrt{72} = \sqrt{36 \times 2} = \sqrt{36} \times \sqrt{2} = 6\sqrt{2}$$

**Method:** Use prime factorisation to find perfect square factors.

$$72 = 2^3 \times 3^2 = (2^2 \times 3^2) \times 2 = 36 \times 2$$

Pairs of prime factors come out of the root; lone factors stay inside.

### Worked examples

$$\sqrt{50} = \sqrt{25 \times 2} = 5\sqrt{2}$$

$$\sqrt{200} = \sqrt{100 \times 2} = 10\sqrt{2}$$

$$\sqrt{48} = \sqrt{16 \times 3} = 4\sqrt{3}$$

$$\sqrt{12} + \sqrt{27} = 2\sqrt{3} + 3\sqrt{3} = 5\sqrt{3}$$

> [!warning] You can only add/subtract **like surds**
> $2\sqrt{3} + 3\sqrt{3} = 5\sqrt{3}$ — same root, so combine the coefficients. But $\sqrt{2} + \sqrt{3}$ **cannot** be simplified further. Surds add like algebra: $2x + 3x = 5x$, but $x + y$ stays as $x + y$.

---

## §2 Multiplying and Dividing Surds

### Multiplication

$$\sqrt{a} \times \sqrt{b} = \sqrt{ab} \quad (a, b \ge 0) \qquad \text{and} \qquad (\sqrt{a})^2 = a \quad (a \ge 0)$$

*Examples:*

$$\sqrt{3} \times \sqrt{5} = \sqrt{15}$$

$$\sqrt{6} \times \sqrt{6} = 6$$

$$(2\sqrt{3})^2 = 4 \times 3 = 12$$

### Expanding brackets with surds

Treat surds like algebra — expand, then simplify:

$$(\sqrt{3} + 1)(\sqrt{3} - 2) = 3 - 2\sqrt{3} + \sqrt{3} - 2 = 1 - \sqrt{3}$$

$$(3 + \sqrt{5})(3 - \sqrt{5}) = 9 - 5 = 4 \qquad \text{(difference of two squares!)}$$

### Division

$$\dfrac{\sqrt{a}}{\sqrt{b}} = \sqrt{\dfrac{a}{b}} \qquad (a \ge 0,\ b > 0)$$

*Example:* $\dfrac{\sqrt{18}}{\sqrt{2}} = \sqrt{\dfrac{18}{2}} = \sqrt{9} = 3$

---

## §3 Rationalising the Denominator

**Rationalising** means rewriting a fraction so there are **no surds in the denominator**.

> **WHY bother?** A surd in the denominator makes it harder to compare sizes, combine fractions, or estimate values. $\dfrac{1}{\sqrt{2}}$ is harder to work with than $\dfrac{\sqrt{2}}{2}$ — the second form immediately shows the value is "half of $\sqrt{2}$."

### Type 1: Single surd denominator — multiply by $\dfrac{\sqrt{a}}{\sqrt{a}}$

$$\dfrac{1}{\sqrt{3}} = \dfrac{1}{\sqrt{3}} \times \dfrac{\sqrt{3}}{\sqrt{3}} = \dfrac{\sqrt{3}}{3}$$

$$\dfrac{5}{\sqrt{2}} = \dfrac{5\sqrt{2}}{2}$$

$$\dfrac{4}{3\sqrt{5}} = \dfrac{4\sqrt{5}}{3 \times 5} = \dfrac{4\sqrt{5}}{15}$$

> **WHY it works:** $\sqrt{a} \times \sqrt{a} = a$ — the surd cancels itself when squared. We're multiplying by $\dfrac{\sqrt{a}}{\sqrt{a}} = 1$, so the value doesn't change.

### Type 2: Binomial denominator — multiply by the **conjugate**

The **conjugate** of $(a + \sqrt{b})$ is $(a - \sqrt{b})$. Their product eliminates the surd via difference of two squares:

$$(a + \sqrt{b})(a - \sqrt{b}) = a^2 - (\sqrt{b})^2 = a^2 - b$$

*Example:*

$$\dfrac{1}{3 + \sqrt{2}} = \dfrac{1}{3 + \sqrt{2}} \times \dfrac{3 - \sqrt{2}}{3 - \sqrt{2}} = \dfrac{3 - \sqrt{2}}{9 - 2} = \dfrac{3 - \sqrt{2}}{7}$$

*Example:*

$$\dfrac{4}{\sqrt{5} - 1} = \dfrac{4(\sqrt{5} + 1)}{(\sqrt{5})^2 - 1^2} = \dfrac{4\sqrt{5} + 4}{4} = \sqrt{5} + 1$$

> [!tip] Spotting the conjugate
> Flip the sign between the two terms. Conjugate of $(2 + \sqrt{3})$ is $(2 - \sqrt{3})$. Conjugate of $(\sqrt{7} - 5)$ is $(\sqrt{7} + 5)$. The surd part stays; the sign changes.

> [!tip] Reading signpost · 阶段停靠路标
> - **IGCSE Extended (`0580` E1.18 / `9260` N7):** §§1–3 (simplifying, expanding, and rationalising single-surd and binomial denominators) cover the entire direct surds syllabus.
> - **Additional Maths (`0606`) & A-Level / IB / AP (`9709`):** fluency in §§1–3 is assumed inside exact quadratics, trigonometry, and calculus; continue through §4 and the worked examples below.

---

## Where Surds Do the Work — Paper Sizes and Camera Lenses

- **ISO 216 paper (`A0`–`A4`).** Why is an `A4` sheet $210\text{ mm} \times 297\text{ mm}$ instead of a "nice" $200 \times 300$? Because cutting a sheet of aspect ratio $r = L / W$ in half across its long side produces a smaller sheet of ratio $W / (L/2) = 2/r$. Demanding that every size share the **exact same shape** forces $r = 2/r \implies r = \sqrt{2}$ (`297 / 210 ≈ 1.4143`). Starting from `A0` with area $1\text{ m}^2$, every photocopier magnification between `A3` and `A4` is an exact $\sqrt{2}$ scale factor.
- **Camera aperture stops (`f/1.4, f/2, f/2.8, f/4, f/5.6, f/8`).** Light reaching a camera sensor is proportional to the circular lens opening's **area** ($\propto d^2$). To halve the light at each click ("one stop"), the diameter must shrink by $\sqrt{2}$ — so the numbers printed around every camera lens barrel are literally the powers of $\sqrt{2}$, rounded to two digits (`1, 1.4, 2, 2.8, 4, 5.6, 8, 11, 16`).

---

## §4 Why is $\sqrt{2}$ Irrational?

$\sqrt{2}$ cannot be written as $\dfrac{p}{q}$ for any integers $p, q$. This was first proved by the ancient Greeks (possibly Hippasus, ~5th century BC) using **proof by contradiction** — assume it's rational, then derive an impossible conclusion.

The full proof is worked step by step in [[Number Sets (Vocab)]], using [[Logic|proof by contradiction]]. The same technique extends to $\sqrt{3}$, $\sqrt{5}$, and in general $\sqrt{n}$ whenever $n$ is not a perfect square.

---

## §5 Worked Examples

### Example 1 — Combining disguised like surds in geometry

A rectangle has length $(\sqrt{75} + \sqrt{12})\text{ cm}$ and width $\sqrt{27}\text{ cm}$. Find its exact perimeter and exact area in simplest form.

*Trigger:* different radicands ($75, 12, 27$) that share a hidden common prime factor ($3$). *Tool:* factor out the largest perfect square from each surd ($\sqrt{ab} = \sqrt{a}\sqrt{b}$), then collect like surds for perimeter and use $(\sqrt{3})^2 = 3$ for area.

- Simplify each side first:
  $$\sqrt{75} = \sqrt{25 \times 3} = 5\sqrt{3}, \qquad \sqrt{12} = \sqrt{4 \times 3} = 2\sqrt{3}, \qquad \sqrt{27} = \sqrt{9 \times 3} = 3\sqrt{3}.$$
- Length $= 5\sqrt{3} + 2\sqrt{3} = 7\sqrt{3}\text{ cm}$; width $= 3\sqrt{3}\text{ cm}$.
- **Perimeter** $= 2(7\sqrt{3} + 3\sqrt{3}) = 2(10\sqrt{3}) = \boxed{20\sqrt{3}\text{ cm}}$.
- **Area** $= (7\sqrt{3})(3\sqrt{3}) = 21 \times 3 = \boxed{63\text{ cm}^2}$ *(two surds multiply back to an integer)*.

### Example 2 — Binomial rationalisation into $a + b\sqrt{c}$ form

Express $\dfrac{7 + 2\sqrt{3}}{2 - \sqrt{3}}$ in the form $a + b\sqrt{3}$, where $a$ and $b$ are integers.

*Trigger:* two-term denominator $(2 - \sqrt{3})$ containing a square root, and target form $a + b\sqrt{3}$ with no fraction. *Tool:* multiply numerator and denominator by the conjugate $(2 + \sqrt{3})$ so difference of two squares clears the root from the denominator.

$$\dfrac{7 + 2\sqrt{3}}{2 - \sqrt{3}} \times \dfrac{2 + \sqrt{3}}{2 + \sqrt{3}} = \dfrac{(7 + 2\sqrt{3})(2 + \sqrt{3})}{2^2 - (\sqrt{3})^2}$$

*Trigger:* product of two surd binomials in the numerator. *Tool:* expand term by term and use $(\sqrt{3})^2 = 3$ before collecting integer and $\sqrt{3}$ parts.

$$= \dfrac{14 + 7\sqrt{3} + 4\sqrt{3} + 2(3)}{4 - 3} = \dfrac{20 + 11\sqrt{3}}{1} = \boxed{20 + 11\sqrt{3}} \quad (a = 20,\ b = 11).$$

---

## Check your understanding

1. Simplify $\sqrt{98} - \sqrt{18} + \sqrt{8}$ into a single surd.
2. Express $\dfrac{6}{\sqrt{7} - 2}$ in the form $a + b\sqrt{7}$, stating the integers $a$ and $b$.
3. True or false: for all positive numbers $x$ and $y$, $\sqrt{x + y} < \sqrt{x} + \sqrt{y}$? Prove your answer in two lines by squaring both sides.

> [!success]- Check your reasoning
> 1. **$6\sqrt{2}$.** $\sqrt{98} = 7\sqrt{2}$, $\sqrt{18} = 3\sqrt{2}$, $\sqrt{8} = 2\sqrt{2} \implies (7 - 3 + 2)\sqrt{2} = \mathbf{6\sqrt{2}}$.
> 2. **$4 + 2\sqrt{7}$ ($a = 4,\ b = 2$).** Multiply by $\dfrac{\sqrt{7} + 2}{\sqrt{7} + 2}$: denominator $= 7 - 4 = 3$; numerator $= 6(\sqrt{7} + 2)$, and $\dfrac{6}{3} = 2 \implies 2\sqrt{7} + 4 = \mathbf{4 + 2\sqrt{7}}$.
> 3. **True** (for $x > 0, y > 0$). Both sides are positive, and $(\sqrt{x} + \sqrt{y})^2 = x + y + 2\sqrt{xy} > x + y = (\sqrt{x + y})^2$ because $2\sqrt{xy} > 0$. Geometrically, this is the triangle inequality on a right-angled triangle with legs $\sqrt{x}$ and $\sqrt{y}$.

---

## §6 Common Misconceptions

1. **Treating $\sqrt{2}$ as approximate.** $\sqrt{2}$ is exact. It is not "about 1.414" — it is the precise length of the diagonal of a unit square. Writing the decimal is an approximation; the surd is the truth.

2. **Adding unlike surds.** $\sqrt{2} + \sqrt{3} \neq \sqrt{5}$. Check: $\sqrt{5} \approx 2.24$ but $\sqrt{2} + \sqrt{3} \approx 1.41 + 1.73 = 3.14$. Surds only combine when the root is the same.

3. **Forgetting to simplify.** $\sqrt{18}$ is correct but not simplified. Always check for perfect square factors: $\sqrt{18} = 3\sqrt{2}$.

4. **Wrong rationalisation with binomials.** For $\dfrac{1}{2 + \sqrt{3}}$, multiplying by $\dfrac{\sqrt{3}}{\sqrt{3}}$ gives $\dfrac{\sqrt{3}}{2\sqrt{3} + 3}$ — the root merely moved to the other term! Use the conjugate $\dfrac{2 - \sqrt{3}}{2 - \sqrt{3}}$ whenever the denominator is a sum or difference.

5. **Squaring a surd and keeping the root.** $(\sqrt{3})^2 = 3$, not $\sqrt{9}$ or $\sqrt{3}^2$. The whole point of squaring a surd is that the root disappears.

6. **Thinking $\sqrt{a^2 + b^2} = a + b$.** This is false for non-zero $a, b$: $\sqrt{9 + 16} = \sqrt{25} = 5$, not $3 + 4 = 7$. The square root does NOT distribute over addition. (This connects to [[Pythagoras Theorem]] — the hypotenuse is $\sqrt{a^2 + b^2}$, not $a + b$.)

---

## §7 Exam Notes

### OxAQA 9260

**Syllabus ref:** N7 (Extension) — calculate exactly with surds, manipulation, simplification, rationalising a denominator.

Extension paper: simplify surds, rationalise denominators (both types), leave answers in exact form. Frequently appears alongside [[Pythagoras Theorem]] (exact lengths) and [[Completing the Square]] (exact roots of quadratics).

### Cambridge 0580 (Extended only)

**Syllabus ref:** E1.18, Surds: understand and use surds, including simplifying expressions and rationalising the denominator. The Core row C1.18 reads "Extended content only", so a Core candidate meets no surds. The papers' standing rule also matters: where a question asks for an exact value, the answer "may need to be given in terms of π or in surd form".

Paper 2 is non-calculator and is where simplifying and rationalising by hand belong; Paper 4 uses surds in context (geometry, quadratics). Typical question: "Express $\dfrac{6}{\sqrt{3}}$ in the form $a\sqrt{3}$."

### Cambridge 0606

The 2025–27 syllabus removed its Indices and surds topic. Surds are now IGCSE Mathematics content that "will not be tested directly but … may be required in response to questions on other topics", in practice whenever an exact answer is wanted from a quadratic or a trigonometric value.

### Cambridge 9709

Prior knowledge, stated in the syllabus: candidates should "be able to carry out simple manipulation of surds", with $\sqrt{12} = 2\sqrt{3}$ given as an example. No question is set on surds as a topic; exact answers throughout Pure 1 and Pure 3 rely on them.

### Beyond these boards

Cambridge 9231 and AP Calculus assume surds without examining them. The idea extends to **algebraic surds** such as $\sqrt{x + 1}$ in calculus (domain restrictions, differentiation by the [[Chain Rule]]), and the proof that $\sqrt{2}$ is irrational is the classic first proof by contradiction.

---

## §8 Connections

- **Prerequisite:** [[Powers and Roots (Vocab)]] — defines square root, cube root, $n$th root
- **Prerequisite:** [[Laws of Indices]] — fractional indices ($a^{1/2} = \sqrt{a}$) underpin all surd manipulation
- **Prerequisite:** [[Factors and Multiples (Vocab)]] — finding perfect square factors
- **Prerequisite:** [[Prime Factorisation (Vocab)]] — prime factorisation reveals which factors come out of the root
- **Leads to:** [[Completing the Square]] — exact roots of quadratics often involve surds
- **Leads to:** [[Trigonometric Ratios]] — exact values: $\sin 45° = \dfrac{\sqrt{2}}{2}$, $\cos 30° = \dfrac{\sqrt{3}}{2}$
- **Leads to:** [[Algebraic Proof]] — surd manipulation appears in proof questions
- **Leads to:** [[Logic|Proof by Contradiction]] — the $\sqrt{2}$ irrationality proof is the classic example
- **Used in:** [[Pythagoras Theorem]] — exact lengths are surds ($\sqrt{a^2 + b^2}$)
- **Used in:** [[Differentiation]] — rewriting $\sqrt{x} = x^{1/2}$ before differentiating

---

## LaTeX Reference

| Symbol | LaTeX | Notes |
|--------|-------|-------|
| $\sqrt{a}$ | `\sqrt{a}` | Square root |
| $\sqrt[n]{a}$ | `\sqrt[n]{a}` | $n$th root |
| $a\sqrt{b}$ | `a\sqrt{b}` | Simplified surd form |
| $\dfrac{1}{\sqrt{a}}$ | `\dfrac{1}{\sqrt{a}}` | Before rationalising |
| $\dfrac{\sqrt{a}}{a}$ | `\dfrac{\sqrt{a}}{a}` | After rationalising |
