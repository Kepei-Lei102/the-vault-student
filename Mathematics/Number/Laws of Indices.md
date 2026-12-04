---
chinese: 指数定律 (zhǐshù dìnglǜ)
aliases:
  - Indices
  - 指数定律
prerequisites:
  - "[[Powers and Roots (Vocab)]]"
  - "[[Four Operations (Vocab)]]"
  - "[[Factors and Multiples (Vocab)]]"
leads_to:
  - "[[Surds]]"
  - "[[Completing the Square]]"
  - "[[Algebraic Proof]]"
  - "[[Power Rule]]"
  - "[[Exponential Growth and Decay]]"
  - "[[Euler's Number]]"
  - "[[Binomial Theorem]]"
  - "[[Standard Form (Vocab)]]"
  - "[[Exponential Graphs (Vocab)]]"
  - "[[Direct and Inverse Proportion (Vocab)]]"
  - "[[Indices in Algebra (Vocab)]]"
  - "[[Logarithms]]"
  - "[[Number Bases]]"
  - "[[Exponential Function]]"
  - "[[Arithmetic and Geometric Progressions]]"
  - "[[Simple and Compound Interest (Vocab)]]"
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
  - syllabus/9260-N6
  - syllabus/9260-N6-Ext
  - syllabus/9260-A6
  - syllabus/0580-E1-7
  - type/definition
  - type/proof
  - notation/index
  - notation/fractional-index
  - misconception/zero-power
  - misconception/negative-index
  - type/deep
---

# Laws of Indices 指数定律

## Definition

The **laws of indices** (指数定律) are rules for simplifying expressions involving powers. They all follow from one idea: $a^n$ means **$n$ copies of $a$ multiplied together**.

$$a^n = \underbrace{a \times a \times \cdots \times a}_{n \text{ times}}$$

Every law below is a *consequence* of this definition — none are arbitrary rules to memorise.

> [!info] Where did index notation come from?
> The idea of repeated multiplication is ancient, but writing it as $a^n$ took centuries. Archimedes (~250 BC) noticed that multiplying powers of 10 corresponds to adding the exponents — essentially Law 1 — but never wrote it as notation. The superscript notation $a^n$ was introduced by **René Descartes** in *La Géométrie* (1637), the same book that gave us $x$-$y$ coordinates. Before Descartes, people wrote $aaa$ for $a^3$. Descartes' compact notation made the index laws *visible* — once you write $a^m \times a^n$, the pattern $a^{m+n}$ practically jumps off the page.

### 中文锚点

把一张纸对折三次，会叠出 $2^3 = 8$ 层；接着再对折四次，原有的每一层又各自翻倍四回，总共变成 $2^{3+4} = 2^7$ 层——反复翻倍本来是相乘，落到对折次数上就变成相加了。反过来，把这段过程倒着放一遍：每摊开一次，层数就除以 $2$；把三次对折全部摊平，回到手里的是一张完整的纸（$2^0 = 1$）而不是凭空消失为零；顺着这个“每摊开一次就除以 $2$”的节奏再退一步，就是把整张纸裁成两半、手里只留半张（$2^{-1} = \tfrac{1}{2}$）。指数为零、为负、为分数，说到底都是让这个计数器保持前后一致——它记的是“翻倍走了几步，甚至只走了半步”，不管你是往前走、往后退，还是停在半路上。

---

> [!tip] Reading signpost · 阶段停靠路标
> - **IGCSE Core (`0580` C1.7 / C2.4, OxAQA `9260` N6 Core):** Focus on **§1 The Seven Laws** (positive, zero, and negative **integer** indices) and **Worked Examples 1, 2, 4**; pause before §2 Fractional Indices.
> - **IGCSE Extended & Beyond (`0580` E1.7 / E2.4, `9260` N6 Ext / A6, `0606`, `9709`):** Read through **§2 Fractional Indices** (including the reciprocal-power equation move $x^{a/b} = c \Rightarrow x = c^{b/a}$) and **Worked Examples 3, 5, 6** — these algebraic rewrites ($1/x^2 = x^{-2}$, $\sqrt{x} = x^{1/2}$) feed directly into [[Surds]], [[Logarithms]], and [[Power Rule]].

## §1 The Seven Laws

### Law 1 — Multiplication: $a^m \times a^n = a^{m+n}$

> **WHY:** $m$ copies of $a$, then $n$ more copies of $a$ — that's $(m + n)$ copies in total.

$$a^m \times a^n = \underbrace{a \times \cdots \times a}_{m} \times \underbrace{a \times \cdots \times a}_{n} = \underbrace{a \times \cdots \times a}_{m+n} = a^{m+n}$$

*Example:* $2^3 \times 2^4 = 2^{3+4} = 2^7 = 128$

### Law 2 — Division: $a^m \div a^n = a^{m-n}$

> **WHY:** $m$ copies on top, $n$ copies on the bottom. Each $a$ on the bottom cancels one $a$ on top ($\dfrac{a}{a} = 1$), so $n$ copies cancel out, leaving $(m - n)$ copies.

$$\dfrac{a^m}{a^n} = \dfrac{\overbrace{a \times a \times a \times \cdots \times a}^{m}}{\underbrace{a \times a \times \cdots \times a}_{n}} = \dfrac{\cancel{a} \times \cancel{a} \times \cdots \times \cancel{a} \times \overbrace{a \times \cdots \times a}^{m-n}}{\cancel{a} \times \cancel{a} \times \cdots \times \cancel{a}} = a^{m-n} \qquad (a \neq 0)$$

*Concrete example:* $\dfrac{5^7}{5^3} = \dfrac{\cancel{5} \times \cancel{5} \times \cancel{5} \times 5 \times 5 \times 5 \times 5}{\cancel{5} \times \cancel{5} \times \cancel{5}} = 5^4 = 625$

### Law 3 — Power of a power: $(a^m)^n = a^{mn}$

> **WHY:** $n$ groups of "$m$ copies of $a$" — that's $m \times n$ copies in total.

$$(a^m)^n = \underbrace{a^m \times a^m \times \cdots \times a^m}_{n} = a^{\overbrace{m + m + \cdots + m}^{n}} = a^{mn}$$

*Example:* $(3^2)^4 = 3^{2 \times 4} = 3^8 = 6561$

### Law 4 — Power of a product: $(ab)^n = a^n b^n$

> **WHY:** $n$ copies of $(ab)$ — rearrange the $a$'s together and the $b$'s together.

$$(ab)^n = \underbrace{(ab)(ab) \cdots (ab)}_{n} = \underbrace{a \cdot a \cdots a}_{n} \times \underbrace{b \cdot b \cdots b}_{n} = a^n b^n$$

*Example:* $(2 \times 5)^3 = 2^3 \times 5^3 = 8 \times 125 = 1000$

### Law 5 — Power of a quotient: $\left(\dfrac{a}{b}\right)^n = \dfrac{a^n}{b^n}$

> **WHY:** Same logic as Law 4 but with division.

$$\left(\dfrac{a}{b}\right)^n = \dfrac{a^n}{b^n} \qquad (b \neq 0)$$

*Example:* $\left(\dfrac{3}{4}\right)^2 = \dfrac{9}{16}$

### Law 6 — Zero index: $a^0 = 1$

> **WHY (pattern argument):** Watch the powers of 2 descend:
>
> | $2^4$ | $2^3$ | $2^2$ | $2^1$ | $2^0$ |
> |-------|-------|-------|-------|-------|
> | 16    | 8     | 4     | 2     | **?** |
>
> Each step divides by 2. So $2^0 = 2 \div 2 = 1$.
>
> **WHY (from Law 2):** $a^n \div a^n = a^{n-n} = a^0$. But any non-zero number divided by itself is 1. So $a^0 = 1$.

$$a^0 = 1 \qquad (a \neq 0)$$

> [!warning] $0^0$ is undefined
> The expression $0^0$ has no agreed-upon value: the "zero index" law says it should be 1, but "$0$ to any power" suggests 0. Most exam boards avoid asking about this edge case, but if pressed, say it is **undefined** (or "indeterminate" at university level).

### Law 7 — Negative index: $a^{-n} = \dfrac{1}{a^n}$

> **WHY (pattern argument):** Continue the pattern from Law 6 downward:
>
> | $2^2$ | $2^1$ | $2^0$ | $2^{-1}$ | $2^{-2}$ |
> |-------|-------|-------|----------|----------|
> | 4     | 2     | 1     | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ |
>
> Each step divides by 2. So $2^{-1} = 1 \div 2 = \dfrac{1}{2}$ and $2^{-2} = \dfrac{1}{2} \div 2 = \dfrac{1}{4}$.
>
> **WHY (from Law 2):** $a^0 \div a^n = a^{0-n} = a^{-n}$. But $a^0 = 1$, so $a^{-n} = \dfrac{1}{a^n}$.

$$a^{-n} = \dfrac{1}{a^n} \qquad (a \neq 0)$$

*Example:* $5^{-3} = \dfrac{1}{5^3} = \dfrac{1}{125}$

> [!tip] Negative index = reciprocal
> A negative index doesn't make the answer negative — it **flips** the number. $2^{-3} = \dfrac{1}{8}$, not $-8$.

---

## §2 Fractional Indices (Extension)

Fractional indices complete the picture by connecting powers to roots.

### $a^{1/n} = \sqrt[n]{a}$

> **WHY (from Law 3):** Let $x = a^{1/n}$. Then $x^n = (a^{1/n})^n = a^{n/n} = a^1 = a$. So $x$ is the number whose $n$th power gives $a$ — that's exactly $\sqrt[n]{a}$.

$$a^{1/2} = \sqrt{a} \qquad a^{1/3} = \sqrt[3]{a} \qquad a^{1/n} = \sqrt[n]{a}$$

### $a^{m/n} = \sqrt[n]{a^m} = (\sqrt[n]{a})^m$

> **WHY:** $a^{m/n} = a^{m \cdot (1/n)} = (a^m)^{1/n} = \sqrt[n]{a^m}$. Equally, $a^{m/n} = a^{(1/n) \cdot m} = (a^{1/n})^m = (\sqrt[n]{a})^m$. Both routes give the same answer.

$$8^{2/3} = (\sqrt[3]{8})^2 = 2^2 = 4 \qquad \text{or} \qquad 8^{2/3} = \sqrt[3]{8^2} = \sqrt[3]{64} = 4$$

> [!tip] Root first, power second
> When computing $a^{m/n}$ without a calculator, **root first** (the $1/n$ part) keeps numbers small. Computing $8^{2/3}$: root first gives $\sqrt[3]{8} = 2$, then $2^2 = 4$. Power first gives $8^2 = 64$, then $\sqrt[3]{64} = 4$. Same answer, harder arithmetic.

### Negative fractional indices

Combine Laws 7 and the fractional rule:

$$a^{-m/n} = \dfrac{1}{a^{m/n}} = \dfrac{1}{(\sqrt[n]{a})^m}$$

*Example:* $27^{-2/3} = \dfrac{1}{27^{2/3}} = \dfrac{1}{(\sqrt[3]{27})^2} = \dfrac{1}{3^2} = \dfrac{1}{9}$

### Solving $x^{a/b} = c$ — the reciprocal-power trick

Once fractional indices are in your hand, an entire family of "find $x$" equations collapses to a single calculator move. Given $x^{a/b} = c$, **raise both sides to the reciprocal power $b/a$**:

$$x^{a/b} = c \;\Longrightarrow\; \left(x^{a/b}\right)^{b/a} = c^{b/a} \;\Longrightarrow\; x = c^{b/a}.$$

The exponents $(a/b)(b/a) = 1$ by Law 3, so the left side becomes $x^1 = x$. The right side is just $c$ raised to a (usually clean) fractional power, which any scientific calculator evaluates directly via the $y^x$ / $x^y$ / $\,\hat{}\,$ key.

*Quick demo:* $x^{2/3} = 4 \;\Rightarrow\; x = 4^{3/2} = (\sqrt 4)^3 = 2^3 = 8$. One step, no two-stage "take cube root, then square."

The same move handles negative fractional exponents: $x^{-2/3} = 4 \;\Rightarrow\; x = 4^{-3/2} = \dfrac{1}{4^{3/2}} = \dfrac{1}{8}$.

> [!tip] Why this trick is calculator-proof
> The conventional approach to $x^{a/b} = c$ is two steps: "take the $b$-th root, then raise to the $a$-th power" (or vice versa). Students often get confused about which to do first, lose sign information on intermediate values, or punch the steps in the wrong order on the calculator. The reciprocal-power move sidesteps all of this — **type $c$, hit the power key, type $b/a$, hit equals.** One operation, no ambiguity. Especially useful when $a/b$ is something like $-3/5$ or $7/4$ where the "root then power" approach gets messy mentally but the single power $c^{b/a}$ is still a clean calculator entry.
>
> Standard caveat: the move assumes the principal real root exists — positive base $c$, or an odd denominator on $b/a$ after reduction. Negative bases with fractional exponents are genuinely ambiguous (this is exactly why 0580/0606/A-Level steer clear of them).
>
> See **Example 6** below for two full worked problems using this technique.

---

## §3 Summary Table

| Law | Rule | Condition | Verbal shortcut |
|-----|------|-----------|-----------------|
| 1 | $a^m \times a^n = a^{m+n}$ | same base | multiply → add indices |
| 2 | $a^m \div a^n = a^{m-n}$ | same base, $a \neq 0$ | divide → subtract indices |
| 3 | $(a^m)^n = a^{mn}$ | — | power of power → multiply indices |
| 4 | $(ab)^n = a^n b^n$ | — | power of product → distribute |
| 5 | $\left(\dfrac{a}{b}\right)^n = \dfrac{a^n}{b^n}$ | $b \neq 0$ | power of quotient → distribute |
| 6 | $a^0 = 1$ | $a \neq 0$ | zero power = 1 |
| 7 | $a^{-n} = \dfrac{1}{a^n}$ | $a \neq 0$ | negative power = reciprocal |
| Ext | $a^{m/n} = (\sqrt[n]{a})^m$ | $a > 0$ (if $n$ even) | fraction power = root then power |

---

## §4 Worked Examples

### Example 1 — Simplify $(5x^3)^2$

*Trigger:* A product $(5 \cdot x^3)$ raised as a whole to an outer power $2$. *Tool:* Distribute the outer exponent across every factor in the bracket (Law 4), then multiply nested exponents (Law 3) — including the numerical coefficient $5$.

$$(5x^3)^2 = 5^2 \times (x^3)^2 = 25x^6 \qquad \text{(Laws 4, 3)}$$

### Example 2 — Simplify $\dfrac{12a^5}{3a^{-2}}$

*Trigger:* Quotient combining numerical coefficients and powers of the same base $a$, with a negative index in the denominator. *Tool:* Divide numbers directly ($12 \div 3$) and subtract exponents top-minus-bottom (Law 2), keeping brackets around $-2$.

$$\dfrac{12a^5}{3a^{-2}} = 4a^{5-(-2)} = 4a^7 \qquad \text{(Laws 2, 7)}$$

### Example 3 — Evaluate $16^{-3/4}$

*Trigger:* Numerical base ($16 = 2^4$) raised to a negative fractional index without a calculator. *Tool:* Take the reciprocal to clear the minus sign (Law 7), then take the $4$th root **before** cubing so intermediate numbers stay small.

$$16^{-3/4} = \dfrac{1}{16^{3/4}} = \dfrac{1}{(\sqrt[4]{16})^3} = \dfrac{1}{2^3} = \dfrac{1}{8}$$

### Example 4 — Solve $2^x = 32$

*Trigger:* Unknown $x$ sits in the **exponent**, and $32$ is an integer power of the base $2$. *Tool:* Rewrite $32 = 2^5$ and equate exponents of the common base $2$.

$$32 = 2^5 \qquad \Rightarrow \qquad 2^x = 2^5 \qquad \Rightarrow \qquad x = 5$$

### Example 5 — Solve $9^x = 27$

*Trigger:* Unknown $x$ sits in the **exponent**, and $27$ is not an integer power of $9$, yet both $9$ and $27$ are powers of a shared prime base $3$. *Tool:* Rewrite both sides in base $3$, collapse $(3^2)^x = 3^{2x}$ via Law 3, and equate indices.

$$9 = 3^2, \quad 27 = 3^3 \qquad \Rightarrow \qquad (3^2)^x = 3^3 \qquad \Rightarrow \qquad 3^{2x} = 3^3 \qquad \Rightarrow \qquad x = \dfrac{3}{2}$$

### Example 6 — Solve $x^{2/3} = 9$ (reciprocal-power trick)

*Trigger:* Unknown $x$ is the **base** raised to a known rational power $a/b = 2/3$. *Tool:* Raise both sides to the reciprocal exponent $b/a = 3/2$ so Law 3 collapses $(x^{2/3})^{3/2}$ to $x^1$.

Raise both sides to the reciprocal power $3/2$:

$$x^{2/3} = 9 \;\Longrightarrow\; x = 9^{3/2} = (\sqrt 9)^3 = 3^3 = 27.$$

Check: $27^{2/3} = (\sqrt[3]{27})^2 = 3^2 = 9$. ✓

The same move on a negative fractional exponent — **solve $x^{-3/4} = 8$**:

$$x = 8^{-4/3} = \dfrac{1}{8^{4/3}} = \dfrac{1}{(\sqrt[3]{8})^4} = \dfrac{1}{2^4} = \dfrac{1}{16}.$$

On a calculator: $8 \;\hat{}\; (-4 \div 3) = 0.0625 = 1/16$. ✓

**Contrast with Examples 4 and 5.** Those examples solve $b^x = c$ where the **exponent** is the unknown — solved by rewriting both sides with the same base. This example solves $x^{a/b} = c$ where the **base** is the unknown — solved by raising both sides to the reciprocal power. Two structurally distinct problem types, two different moves. Recognising which type a problem is is the first step; the calculator does the rest.

---

## §4a Where Index Laws Do Real Work

- **Earthquake energy and decibels (ratio scales):** Seismologists use moment magnitude $M$, where radiated seismic energy scales as $E \propto 10^{1.5 M}$. Comparing a magnitude-$7$ earthquake with a magnitude-$5$ one is pure Law 2 + fractional indices:
  $$\dfrac{E_7}{E_5} = \dfrac{10^{1.5 \times 7}}{10^{1.5 \times 5}} = 10^{10.5 - 7.5} = 10^3 = 1000,$$
  whereas a $+1$ step in magnitude multiplies energy by $10^{3/2} = (\sqrt{10})^3 \approx 31.6$.
- **Binary storage and radioactive half-life:** A computer with $1\text{ KiB} = 2^{10}\text{ bytes}$ per page and $2^{20}$ pages holds $2^{10} \times 2^{20} = 2^{30}\text{ bytes} = 1\text{ GiB}$ (Law 1; see [[Number Bases]]). In nuclear physics, a sample with half-life $T$ after time $t$ retains fraction $2^{-t/T}$ — negative fractional indices evaluate remaining mass at any non-integer fraction of a half-life.

---

## §5 Common Misconceptions

1. **Adding indices when multiplying different bases.** $2^3 \times 3^2 \neq 6^5$. Law 1 requires the **same base**. $2^3 \times 3^2 = 8 \times 9 = 72$ — just multiply the values.

2. **Thinking $a^0 = 0$.** Both the halving pattern and $a^n \div a^n = a^{n-n}$ show $a^0 = 1$ for every $a \neq 0$.

3. **Negative index makes a negative answer.** $2^{-3} = \dfrac{1}{8}$, NOT $-8$. The negative index creates a **reciprocal**, not a negative number.

4. **Forgetting to apply the power to the coefficient.** $(3x^2)^3 = 3^3 x^6 = 27x^6$, NOT $3x^6$. The power distributes to everything inside the bracket (Law 4).

5. **Wrong order with fractional indices.** $8^{2/3} \neq 8^2 \div 3$. The denominator is the root, the numerator is the power: $8^{2/3} = (\sqrt[3]{8})^2 = 4$.

6. **Confusing $(a^m)^n$ with $a^m \times a^n$.** $(a^m)^n = a^{mn}$ (multiply indices) but $a^m \times a^n = a^{m+n}$ (add indices). The bracket makes the difference.

7. **Applying Law 1 to addition.** $a^m + a^n \neq a^{m+n}$. The laws only work with multiplication and division, NOT addition and subtraction. There is no "law of indices" for $2^3 + 2^4$.

---

## Check your understanding

1. Without a calculator, evaluate $\left(\dfrac{8}{27}\right)^{-2/3}$.
   > [!success]- Check your reasoning
   > Clear the negative exponent by flipping the fraction first (Laws 5 & 7): $\left(\dfrac{27}{8}\right)^{2/3}$. Take cube roots before squaring: $\left(\dfrac{\sqrt[3]{27}}{\sqrt[3]{8}}\right)^2 = \left(\dfrac{3}{2}\right)^2 = \mathbf{\dfrac{9}{4}}$.

2. Solve both equations without a calculator and name what differs structurally between them: (a) $8^x = \dfrac{1}{4}$, and (b) $x^{-3/2} = 8$.
   > [!success]- Check your reasoning
   > - **(a) Unknown in the exponent** — rewrite in shared prime base $2$: $(2^3)^x = 2^{-2} \Rightarrow 2^{3x} = 2^{-2} \Rightarrow x = \mathbf{-\dfrac{2}{3}}$.
   > - **(b) Unknown in the base** — raise both sides to the reciprocal power $-2/3$: $x = 8^{-2/3} = \dfrac{1}{(\sqrt[3]{8})^2} = \mathbf{\dfrac{1}{4}}$.

3. Simplify $2^5 + 2^5$ as a single power of $2$, and explain why the answer is neither $4^5$ nor $2^{10}$.
   > [!success]- Check your reasoning
   > Index laws do not apply directly to addition; factor out how many copies of $2^5$ are being added: $2^5 + 2^5 = 2 \times 2^5 = 2^1 \times 2^5 = \mathbf{2^6}$ ($32 + 32 = 64$). Writing $2^{10}$ confuses $2^5 + 2^5$ with $2^5 \times 2^5$.

---

## §6 Exam Notes

### OxAQA 9260

**Syllabus ref:** N6 (Core) — index laws for integer powers. N6 (Extension) — fractional powers. A6 — index laws applied in algebraic expressions.

Both papers allow calculators, but expect students to simplify expressions like $(5x^3)^2$ and $12a^5 \div 3a^{-2}$ algebraically. Solving equations like $2^x = 32$ and $9^x = 27$ by equating bases appears regularly.

### Cambridge 0580 (Core and Extended)

**Syllabus ref:** C1.7 and E1.7, Indices I; C2.4 and E2.4, Indices II. Core stops at positive, zero and negative **integer** indices. Extended adds **fractional** indices, so §2 is Extended only.

Papers 1 and 2 are non-calculator, which is where evaluating $16^{-3/4}$ or $2^{-3} \times 2^4$ by hand belongs; Papers 3 and 4 allow a calculator. Simplifying with the laws and solving an equation such as $2^x = 32$ can appear on any of them. Typical Extended question: "Simplify $6x^7 y^4 \times 5x^{-5} y$."

### Cambridge 0606

The syllabus states that IGCSE Mathematics content "such as surds and indices, will not be tested directly but it may be required in response to questions on other topics", and the 2025–27 revision removed the old Indices and surds topic. In practice the laws are needed throughout, particularly for differentiation (the [[Power Rule]] requires rewriting first, e.g. $\dfrac{1}{x^2} = x^{-2}$).

### Cambridge 9709

Prior knowledge: the syllabus assumes IGCSE content and says this "includes the use of indices and surds". Indices are named again in Pure 2 §2.2 and Pure 3 §3.2, which require the relationship between logarithms and indices and the solution of equations and inequalities in which the unknown appears in indices; [[Logarithms]] takes that up.

### Not examined as a topic

Cambridge 9231 and AP Calculus assume the laws and set no question on them as such. At that level they work inside logarithm rules ($\log a^n = n \log a$ comes from the index laws), differentiation and exponential equations. Irrational indices ($a^{\sqrt{2}}$, $a^{\pi}$) and the definition $a^x = e^{x \ln a}$ belong to university analysis.

> [!info] Beyond syllabus — Why does $a^{\pi}$ even make sense?
> The seven laws are proved for integer indices, then extended to fractions via roots. But what about $2^{\pi}$? You can't multiply 2 by itself $\pi$ times. The answer: define $a^x = e^{x \ln a}$ using the exponential function, then verify that all seven laws still hold. This is the rigorous university definition. At IGCSE/IB level, we treat irrational indices as "the limit of rational approximations" — $2^{3.14} \approx 2^{314/100}$, and the calculator handles the rest.

---

## §7 Connections

- **Prerequisite:** [[Powers and Roots (Vocab)]] — defines base, index, square root, cube root
- **Prerequisite:** [[Four Operations (Vocab)]] — multiplication and division underpin the laws
- **Prerequisite:** [[Factors and Multiples (Vocab)]] — HCF/LCM of indices in prime factorisation
- **Leads to:** [[Surds]] — rationalising denominators uses negative and fractional indices
- **Leads to:** [[Algebraic Proof]] — index laws feature in algebraic proof questions
- **Leads to:** [[Power Rule]] — $\dfrac{d}{dx}(x^n) = nx^{n-1}$ requires rewriting using index laws
- **Leads to:** [[Exponential Growth and Decay]] — exponential functions build on index laws
- **Leads to:** [[Binomial Theorem]] — expansion of $(a+b)^n$ uses index manipulation
- **Leads to:** [[Standard Form (Vocab)]] — $a \times 10^n$ is an index law application
- **Parallel:** [[Prime Factorisation (Vocab)]] — writing numbers in index form
- **Parallel:** [[Order of Operations (Vocab)]] — indices come before multiplication in BIDMAS

---

## LaTeX Reference

| Symbol | LaTeX | Notes |
|--------|-------|-------|
| $a^n$ | `a^n` | Power / index notation |
| $a^{-n}$ | `a^{-n}` | Negative index |
| $a^{m/n}$ | `a^{m/n}` | Fractional index |
| $\sqrt[n]{a}$ | `\sqrt[n]{a}` | $n$th root (= $a^{1/n}$) |
| $\dfrac{a^m}{a^n}$ | `\dfrac{a^m}{a^n}` | Division of powers |
| $(a^m)^n$ | `(a^m)^n` | Power of a power |
