---
chinese: 一次不等式 (yīcì bùděngshì)
aliases:
  - 一次不等式
prerequisites:
  - "[[Algebraic Expressions (Vocab)]]"
  - "[[Linear Equations (Vocab)]]"
  - "[[Ordering and Inequalities Notation (Vocab)]]"
  - "[[Set-Builder Notation]]"
leads_to:
  - "[[Graphical Inequalities (Vocab)]]"
  - "[[Modulus Function]]"
  - "[[Quadratic Inequalities]]"
  - "[[Squeeze Theorem]]"
tags:
  - subject/mathematics
  - domain/algebra
  - level/IGCSE
  - curriculum/OxAQA-9260
  - curriculum/Cambridge-0580
  - syllabus/9260-A23
  - syllabus/0580-E2-6
  - type/vocabulary
  - misconception/flip-inequality-when-dividing-negative
---

# Linear Inequalities 一次不等式

## Definition

A **linear inequality** (一次不等式) looks like a linear equation but with an inequality sign instead of $=$. It describes a **range** of values rather than a single solution.

$$2x + 3 > 7 \qquad \Rightarrow \qquad x > 2$$

The solution is not a point but an **interval** — every number greater than $2$ works.

### 中文锚点

口袋里有50元，回家的车费要留8元，剩下的钱可以买几本6元的笔记本？这里问的不是“必须买几本”，而是“哪些买法都没超支”。买零本到七本都可以，买八本就动了车费。不等式做的正是这件事：把一条限制写清楚，留下所有符合限制的选择，而不是硬找出唯一一个答案。

---

## Key Vocabulary

| English | 中文 | Notes |
|---------|------|-------|
| inequality | 不等式 (bùděngshì) | An order comparison between two expressions using $<$, $>$, $\leq$, or $\geq$ (weak inequalities allow equality at the boundary) |
| strict inequality | 严格不等式 | $<$ or $>$ — the boundary value is **not** included |
| weak inequality | 非严格不等式 | $\leq$ or $\geq$ — the boundary value **is** included |
| solve | 解 (jiě) | Find the full set (interval) of values that satisfy the inequality |
| number line | 数轴 (shùzhóu) | Used to represent the solution set visually |
| open circle ○ | 空心圆 | Marks a boundary value that is **not** included ($<$ or $>$) |
| closed circle ● | 实心圆 | Marks a boundary value that **is** included ($\leq$ or $\geq$) |
| integer values | 整数值 | "List the integer values of $n$ that satisfy…" |
| double inequality | 双重不等式 | $3 < x \leq 7$ — $x$ satisfies both $3 < x$ and $x \leq 7$ simultaneously |

---

## Solving — Sign and Zero Rules

Rearranging a linear inequality looks like solving a linear equation, **provided you track the sign (and non-zeroness) of whatever you multiply or divide by**:

- **Adding or subtracting any expression** on both sides **preserves** the inequality direction ($a < b \iff a + c < b + c$).
- **Multiplying or dividing by a strictly positive constant ($k > 0$)** **preserves** the inequality direction.
- **Multiplying or dividing by a strictly negative constant ($k < 0$)** **reverses** the inequality direction ($<$ ↔ $>$, $\leq$ ↔ $\geq$).
- **Zero and variable-sign expressions are forbidden shortcuts:** you can never divide by $0$; multiplying both sides by $0$ collapses $a < b$ into $0 < 0$ (destroying the solution set); and you must **never** multiply both sides by an algebraic factor like $(x - 2)$ whose sign could be positive or negative without splitting into cases (see [[Rational Functions and Graphs]]).

> [!warning] THE sign-flip rule when multiplying or dividing by a negative
> $$-2x > 6 \;\Rightarrow\; x < -3$$
> Dividing by $-2 < 0$ **flips** $>$ to $<$.

> [!tip] WHY does the sign flip?
> Multiplying by $-1$ reflects the number line: numbers that were "to the right" (larger) land "to the left" (smaller). If $a > b$, then $-a < -b$. Try it: $5 > 3$, but $-5 < -3$. The reflection reverses the order. This is the same reason the number line "mirrors" around zero.

**Example — double inequality:** Solve $-3 \leq 2x - 1 < 7$.

Work on all three parts at once: add $1$ throughout, then divide by $2$:

$$-2 \leq 2x < 8 \;\Rightarrow\; -1 \leq x < 4$$

On a number line: closed circle at $-1$, open circle at $4$, solid line between them.

**Example — "list the integers":** List the integer values of $n$ satisfying $-1 \leq n < 4$.

$n = -1, 0, 1, 2, 3$ (not $4$ — the circle at $4$ is open).

---

## Common Mistakes

1. **Forgetting to flip when dividing by a negative.** The #1 error. $-3x \geq 12$ gives $x \leq -4$, not $x \geq -4$.
2. **Including the boundary on the wrong end.** In $-1 \leq x < 4$, the $-1$ is included (closed circle, $\leq$) but $4$ is not (open circle, $<$). Read the symbols.
3. **Number line notation mix-up.** Open circle = not included ($<, >$). Closed circle = included ($\leq, \geq$). Some textbooks use arrows; 9260/0580 use circles.

## Check your understanding

1. Solve $7 - 3x \leq 19$ and state the smallest integer $x$ that satisfies it.
   > [!success]- Check your reasoning
   > Subtract $7$: $-3x \leq 12$. Divide by $-3 < 0$ (**flip** $\leq$ to $\geq$): $x \geq -4$. Since $\geq$ includes the boundary, the smallest integer is **$-4$**.

2. Why is multiplying both sides of $\dfrac{6}{x} > 2$ by $x$ to write $6 > 2x \Rightarrow x < 3$ wrong?
   > [!success]- Check your reasoning
   > Because the sign of $x$ is unknown! If $x < 0$ (say $x = -1$), $\dfrac{6}{-1} = -6$ is **not** $> 2$: multiplying by a negative $x$ would have flipped $>$ to $<$. Splitting by sign ($x > 0$ gives $0 < x < 3$; $x < 0$ makes LHS negative so no negative solutions) yields **$0 < x < 3$**, not $x < 3$.

---

## Exam Notes

### OxAQA 9260 / Cambridge 0580

**Syllabus ref:** A23 (9260) / E2.6 (0580, Extended; Core has no solving of linear inequalities). Typical parts: (a) solve a linear or double inequality, (b) represent the solution set on a number line with open/closed circles, (c) list the integer values in a bounded interval such as $-2 < n \leq 3$.

### Cambridge 0606 Additional Maths & A-Level (`9709`)

Assumed prior knowledge on `0606` and `9709` rather than examined standalone. Note that **quadratic, cubic, and rational inequalities do *not* reduce directly to a single linear inequality** — those require critical values paired with a parabola sketch or sign chart ([[Quadratic Inequalities]], [[Cubic Graphs]], [[Rational Functions and Graphs]]). Linear inequalities finish the individual linear branches (for example, after splitting $\lvert 2x - 3 \rvert > 5$ into $2x - 3 > 5$ or $2x - 3 < -5$ in [[Modulus Function]]) and express the resulting intervals.

---

## Connections

- **Prerequisite:** [[Algebraic Expressions (Vocab)]] — the language of terms and operations
- **Leads to:** [[Graphical Inequalities (Vocab)]] — extending 1D inequalities to 2D regions on the coordinate plane
- **Parallel:** [[Quadratic Equations]] — quadratic inequalities (A-Level) combine this sign-flipping rule with parabola sketching
