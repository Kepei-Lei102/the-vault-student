---
chinese: 生成函数 (shēngchéng hánshù) — 又称母函数
aliases:
  - 生成函数
  - 母函数
prerequisites:
  - "[[Counting Problems]]"
  - "[[Binomial Series]]"
  - "[[Arithmetic and Geometric Progressions]]"
  - "[[Partial Fractions]]"
  - "[[Sequences]]"
leads_to: []
tags:
  - subject/mathematics
  - domain/combinatorics
  - domain/sequences-and-series
  - level/A-Level
  - level/IB-HL
  - level/university
  - level/enrichment
  - type/deep
  - type/technique
  - type/concept
  - notation/ogf-bracket-xn
  - misconception/x-must-be-evaluated
  - misconception/formal-series-needs-convergence
  - misconception/multiplying-ogfs-without-independence
  - misconception/forgetting-initial-terms-in-recurrence
---

# Generating Functions 生成函数

> *"A generating function is a clothesline on which we hang up a sequence of numbers for display." — Herbert Wilf. Counting by hand fails the moment constraints pile up: "at most 4 apples, an even number of bananas, unlimited oranges, total 10." A generating function hands the whole mess to high-school algebra. Encode each choice as a power of $x$, multiply the polynomials, and the ordinary exponent rule $x^a \cdot x^b = x^{a+b}$ counts every valid combination automatically — then goes further, factoring standard dice into a bizarre twin pair, turning the Fibonacci recurrence into Binet's formula in five lines, and proving Euler's partition theorem in three.*

## Definition

### Formal

Given any sequence of numbers $(a_0, a_1, a_2, \dots)$, its **ordinary generating function (OGF)** is the **formal power series**

$$A(x) = \sum_{n=0}^{\infty} a_n x^n = a_0 + a_1 x + a_2 x^2 + a_3 x^3 + \cdots$$

The **coefficient extractor** $[x^n]A(x)$ denotes the coefficient of $x^n$ in the expansion of $A(x)$:

$$[x^n]A(x) = a_n.$$

Two formal power series are equal if and only if they have the same coefficient at every $n \ge 0$. Because $x$ is an **indeterminate** (a formal symbol rather than a number to substitute), algebraic identities such as $(1-x)(1 + x + x^2 + \cdots) = 1$ hold purely by matching coefficients — no radius-of-convergence check is required unless you later substitute a numeric value for $x$.

### Intuitive

You already know how to store a list of digits in one number: $305$ packs $(3, 0, 5)$ onto the placeholders $10^2, 10^1, 10^0$ — except base 10 *carries* whenever a slot hits 10, scrambling the digits together. A generating function uses $x^0, x^1, x^2, \dots$ as placeholders that **never carry**. You can park $42$ or $627$ in front of $x^{10}$ and it stays isolated in its own pocket. Better still, when you multiply two generating functions, $x^i \cdot x^j = x^{i+j}$ adds the pocket labels automatically — so multiplying polynomials performs exhaustive casework over every possible split $i + j = n$ without a single missed or double-counted case.

### 中文锚点

想知道用 1 元、2 元和 5 元硬币凑出 10 元一共有多少种凑法，要是靠手算，就只能一条条穷举，生怕漏掉或者算重。生成函数（组合数学里常称母函数）把这件事直接翻成了多项式乘法：给每种硬币各写一条式子，用 $x$ 的次方来记它凑出的金额——1 元硬币是 $1 + x + x^2 + \dots$，2 元是 $1 + x^2 + x^4 + \dots$，5 元是 $1 + x^5 + x^{10} + \dots$。这里的 $x$ 不是要求解的未知数，只是个占位符——给金额贴个标签，让不同次方的项彼此分开。把这几条式子一乘，最基本的指数运算法则 $x^a \cdot x^b = x^{a+b}$ 会自动把各枚硬币的面值加起来，并把所有刚好凑成 10 元的组合全归拢到 $x^{10}$ 这一项里。不用再一个个分类去数，$x^{10}$ 前面合并出来的那个系数，就是凑法的精确总数。

![[gf-coin-machine-comic.webp|740]]

---

## Key Vocabulary

| English | 中文 | Meaning / gotcha |
|---|---|---|
| generating function (GF) | 生成函数 / 母函数 | a formal power series encoding a sequence as its coefficients |
| ordinary generating function (OGF) | 普通生成函数 | $A(x) = \sum_{n \ge 0} a_n x^n$; default tool for **unlabelled** counting and recurrences |
| exponential generating function (EGF) | 指数生成函数 | $\hat{A}(x) = \sum_{n \ge 0} a_n \frac{x^n}{n!}$; tool for **labelled** arrangements (permutations) |
| formal power series | 形式幂级数 | a power series manipulated purely algebraically without requiring numeric convergence |
| coefficient extractor $[x^n]A(x)$ | 提取 $x^n$ 的系数 | notation for the coefficient $a_n$ sitting in front of $x^n$ |
| convolution (Cauchy product) | 卷积 / 柯西乘积 | the coefficient sequence of $A(x)B(x)$: $c_n = \sum_{k=0}^{n} a_k b_{n-k}$ |
| integer partition $p(n)$ | 整数分拆 | the number of ways to write $n$ as a sum of positive integers, order ignored |

> [!warning] Notation & scope trap
> Do not confuse an **ordinary generating function** $A(x) = \sum a_n x^n$ (where $a_n$ can be *any* integer count, like $p(10) = 42$ or $F_{10} = 55$) with a **probability generating function** $G_X(t) = \sum P(X=k)\,t^k$ ([[Probability Generating Functions]]). A PGF is simply an OGF whose coefficients are probabilities summing to $G_X(1) = 1$; for a general combinatorial OGF, plugging in $x = 1$ may diverge ($1 + 1 + 1 + \cdots$) and is usually meaningless unless the series is finite.

---

## 1. The dictionary — sequences turned into closed forms

The real power of generating functions comes from collapsing an infinite series into a tiny rational expression, doing algebra on the closed form, and expanding back at the end. Six workhorse series cover nearly every combinatorial calculation (all derived from [[Arithmetic and Geometric Progressions]] and [[Binomial Series]]):

| Closed form | Expanded series | Coefficient $[x^n]$ | Combinatorial meaning |
|---|---|---|---|
| $\dfrac{1}{1-x}$ | $1 + x + x^2 + x^3 + \cdots$ | $1$ | unlimited copies of a weight-1 item |
| $\dfrac{1}{1-x^k}$ | $1 + x^k + x^{2k} + x^{3k} + \cdots$ | $1$ if $k \mid n$, else $0$ | unlimited copies of a weight-$k$ item (a $k$-yuan coin) |
| $\dfrac{1 - x^{m+1}}{1-x}$ | $1 + x + x^2 + \cdots + x^m$ | $1$ for $0 \le n \le m$, else $0$ | **at most $m$ copies** of a weight-1 item |
| $\dfrac{1}{1 - cx}$ | $1 + cx + c^2 x^2 + \cdots$ | $c^n$ | geometric sequence with ratio $c$ |
| $(1 + x)^m$ | $\sum_{n=0}^{m} \binom{m}{n} x^n$ | $\dbinom{m}{n}$ | choosing $n$ distinct items out of $m$ |
| $\dfrac{1}{(1-x)^k}$ | $\sum_{n=0}^{\infty} \binom{n+k-1}{k-1} x^n$ | $\dbinom{n+k-1}{k-1}$ | **Stars and Bars**: $n$ identical items into $k$ distinct bins |

**Why the last row is true (derivation from [[Binomial Series]]):** apply the generalised binomial expansion to $(1 - x)^{-k}$ with index $-k$:

$$[x^n](1 - x)^{-k} = \frac{(-k)(-k-1)\cdots(-k-n+1)}{n!}(-1)^n = \frac{(k)(k+1)\cdots(k+n-1)}{n!} = \binom{n+k-1}{n} = \binom{n+k-1}{k-1}.$$

Notice how cleanly that connects algebra and counting: $(1-x)^{-k} = (1 + x + x^2 + \cdots)^k$ multiplies $k$ unlimited bins together, so $[x^n](1-x)^{-k}$ counts the non-negative integer solutions to $x_1 + x_2 + \cdots + x_k = n$ — re-proving Stars and Bars ([[Counting Problems]]) in one line!

---

## 2. Multiplication is convolution — coins and bounded sums

Multiply two generating functions $A(x) = \sum_{i \ge 0} a_i x^i$ and $B(x) = \sum_{j \ge 0} b_j x^j$:

$$A(x)\,B(x) = \sum_{n=0}^{\infty} \left(\sum_{k=0}^{n} a_k\, b_{n-k}\right) x^n.$$

That inner sum $c_n = \sum_{k=0}^{n} a_k b_{n-k}$ is the **discrete convolution** (Cauchy product) of the two sequences. Visually, multiplying two polynomials lays out every pair $(i, j)$ in a grid, and collecting the coefficient of $x^n$ sweeps along the **anti-diagonal** $i + j = n$:

![[gf-convolution-grid.svg|750]]

### Making change with ¥1, ¥2, and ¥5 coins

How many ways can you make $n$ yuan using unlimited ¥1, ¥2, and ¥5 coins? Each denomination contributes independently to the total, so we multiply their three generating functions:

$$C(x) = \underbrace{(1 + x + x^2 + \cdots)}_{\text{¥1 coins}} \underbrace{(1 + x^2 + x^4 + \cdots)}_{\text{¥2 coins}} \underbrace{(1 + x^5 + x^{10} + \cdots)}_{\text{¥5 coins}} = \frac{1}{(1-x)(1-x^2)(1-x^5)}.$$

Every term in the expanded product corresponds uniquely to a valid triple $(c_1, c_2, c_5)$ with $1c_1 + 2c_2 + 5c_5 = n$. Reading off coefficients (verified against brute-force enumeration in [`generating-functions-lab.py`](generating-functions-lab.py)):

$$[x^5]C(x) = 4, \qquad [x^{10}]C(x) = 10, \qquad [x^{20}]C(x) = 29.$$

### Bounded sums — Inclusion–Exclusion for free

Suppose you want the number of integer solutions to $a + b + c = 10$ with $0 \le a, b, c \le 5$. Without upper bounds, Stars and Bars gives $\binom{12}{2} = 66$. With upper bounds, hand-crafted Inclusion–Exclusion is notoriously error-prone — yet with generating functions it writes itself:

$$[x^{10}](1 + x + x^2 + x^3 + x^4 + x^5)^3 = [x^{10}]\left(\frac{1 - x^6}{1 - x}\right)^3 = [x^{10}]\,(1 - 3x^6 + 3x^{12} - x^{18})\,(1 - x)^{-3}.$$

Only terms of degree $\le 10$ in the numerator can contribute to $x^{10}$: take $1$ times $[x^{10}](1-x)^{-3}$ and $-3x^6$ times $[x^4](1-x)^{-3}$:

$$[x^{10}] = \binom{10+2}{2} - 3\binom{4+2}{2} = \binom{12}{2} - 3\binom{6}{2} = 66 - 3(15) = 21.$$

Look at what just happened: $(1 - x^6)^3 = 1 - 3x^6 + 3x^{12} - x^{18}$ **automatically generated the alternating Inclusion–Exclusion signs** (all ways, minus 1 variable overflowing 6, plus 2 variables overflowing, minus all 3)!

---

## 3. Factoring backwards — Sicherman dice

Here is the clearest proof that generating functions can discover objects you would never stumble onto by trial and error.

When you roll two standard six-sided dice, each die has generating function $D(x) = x + x^2 + x^3 + x^4 + x^5 + x^6$, so the generating function for their **sum** is $D(x)^2$. Can we relabel two six-sided dice with *different* positive integers so that their sum has the **exact same distribution** as two normal dice (`1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1` for sums $2$ through $12$)?

Instead of guessing faces, **factor $D(x)$ completely over $\mathbb{Z}[x]$**:

$$D(x) = x(1 + x + x^2 + x^3 + x^4 + x^5) = x(1 + x)(1 + x^2 + x^4) = x(1 + x)(1 + x + x^2)(1 - x + x^2).$$

Therefore the two-die sum polynomial is

$$D(x)^2 = x^2\,(1 + x)^2\,(1 + x + x^2)^2\,(1 - x + x^2)^2.$$

Any valid pair of dice $(P(x), Q(x))$ must satisfy three rules:
1. **No zero faces:** both $P(x)$ and $Q(x)$ must be divisible by $x$, so each gets one factor of $x$.
2. **Six faces each:** $P(1) = Q(1) = 6 = 2 \times 3$. Since $(1+x)|_{x=1} = 2$, $(1+x+x^2)|_{x=1} = 3$, and $(1-x+x^2)|_{x=1} = 1$, *each* die must take exactly one $(1+x)$ and one $(1+x+x^2)$!
3. **Free choice on $(1 - x + x^2)^2$:** because it evaluates to $1$ at $x=1$, we can either split it $1 + 1$ (giving back standard dice!) or give **both** copies to Die 2 and **zero** to Die 1:

$$P(x) = x(1+x)(1+x+x^2) = x + 2x^2 + 2x^3 + x^4 \;\longrightarrow\; \{1, 2, 2, 3, 3, 4\},$$
$$Q(x) = x(1+x)(1+x+x^2)(1-x+x^2)^2 = x + x^3 + x^4 + x^5 + x^6 + x^8 \;\longrightarrow\; \{1, 3, 4, 5, 6, 8\}.$$

These are the **Sicherman dice** (discovered by George Sicherman in 1978). Not only did polynomial factorisation construct them in four lines — unique factorisation in $\mathbb{Z}[x]$ **proves no other non-standard positive-integer pair exists.**

![[gf-sicherman-dice.svg|740]]

Watch the `(1 - x + x²)` factor slide from Die 1 to Die 2 while the sum distribution stays completely locked:

![[gf-sicherman-dice.mp4]]

---

## 4. Solving recurrences — Fibonacci to Binet in five lines

A recurrence relation tells you how each term depends on earlier terms, which feels stuck in step-by-step iteration. Generating functions convert a linear recurrence into an algebraic equation for the entire infinite sequence at once.

Take the **Fibonacci sequence** $F_0 = 0,\; F_1 = 1,\; F_n = F_{n-1} + F_{n-2}$ for $n \ge 2$. Let $F(x) = \sum_{n=0}^{\infty} F_n x^n$.

1. **Multiply the recurrence by $x^n$ and sum over $n \ge 2$:**
   $$\sum_{n=2}^{\infty} F_n x^n = \sum_{n=2}^{\infty} F_{n-1} x^n + \sum_{n=2}^{\infty} F_{n-2} x^n.$$
2. **Rewrite every sum in terms of $F(x)$** (peeling off initial terms carefully!):
   - LHS: $F(x) - F_0 - F_1 x = F(x) - x$.
   - First RHS term: $x\sum_{n=2}^{\infty} F_{n-1} x^{n-1} = x(F(x) - F_0) = xF(x)$.
   - Second RHS term: $x^2\sum_{n=2}^{\infty} F_{n-2} x^{n-2} = x^2 F(x)$.
3. **Solve for $F(x)$:**
   $$F(x) - x = xF(x) + x^2 F(x) \implies \boxed{\;F(x) = \frac{x}{1 - x - x^2}\;}$$
4. **Split with [[Partial Fractions]]:** factor $1 - x - x^2 = (1 - \phi x)(1 - \psi x)$ where $\phi = \frac{1+\sqrt{5}}{2}$ and $\psi = \frac{1-\sqrt{5}}{2}$ (check: $\phi + \psi = 1$ and $\phi\psi = -1$, with $\phi - \psi = \sqrt{5}$). Setting $\frac{x}{(1-\phi x)(1-\psi x)} = \frac{A}{1-\phi x} + \frac{B}{1-\psi x}$ yields $A = \frac{1}{\sqrt{5}}$ and $B = -\frac{1}{\sqrt{5}}$:
   $$F(x) = \frac{1}{\sqrt{5}}\left(\frac{1}{1 - \phi x} - \frac{1}{1 - \psi x}\right).$$
5. **Expand each geometric series and read off $[x^n]F(x)$:**
   $$\boxed{\;F_n = \frac{\phi^n - \psi^n}{\sqrt{5}} = \frac{1}{\sqrt{5}}\left[\left(\frac{1+\sqrt{5}}{2}\right)^n - \left(\frac{1-\sqrt{5}}{2}\right)^n\right].\;}$$

That is **Binet's formula** — irrational $\sqrt{5}$ terms cancelling at every integer $n$ to produce $0, 1, 1, 2, 3, 5, 8, 13, 21, 34, \dots$ — derived without guessing a characteristic root ansatz!

---

## 5. Integer partitions — Euler's product and a three-line miracle

What if you allow coins of **every** positive integer denomination $1, 2, 3, 4, \dots$? Then you are counting **integer partitions** $p(n)$ — the number of ways to write $n$ as a sum of positive integers ignoring order (e.g. $p(4) = 5$: $4$, $3+1$, $2+2$, $2+1+1$, $1+1+1+1$). Extending §2's coin product across every $k \ge 1$ gives **Euler's partition generating function** (the engine behind [[Ramanujan and Hardy]]):

$$P(x) = \sum_{n=0}^{\infty} p(n)\,x^n = \prod_{k=1}^{\infty} \frac{1}{1 - x^k} = 1 + x + 2x^2 + 3x^3 + 5x^4 + 7x^5 + \cdots + 42x^{10} + \cdots + 627x^{20} + \cdots$$

Now watch generating functions pull off a proof that looks impossible by hand.

**Euler's Partition Theorem (1748):** *For every integer $n \ge 1$, the number of partitions of $n$ into **distinct** parts equals the number of partitions of $n$ into **odd** parts.* (For example, at $n = 6$: distinct parts are $6,\; 5+1,\; 4+2,\; 3+2+1$ — **4 ways**; odd parts are $5+1,\; 3+3,\; 3+1+1+1,\; 1+1+1+1+1+1$ — also **4 ways**!)

**Proof in three lines of algebra:**
- Each part $k$ used *at most once* (distinct parts) has factor $(1 + x^k)$, so $D(x) = \prod_{k=1}^{\infty} (1 + x^k)$.
- Rewrite each factor using the difference of two squares $1 + x^k = \dfrac{1 - x^{2k}}{1 - x^k}$:
  $$D(x) = \prod_{k=1}^{\infty} \frac{1 - x^{2k}}{1 - x^k} = \frac{(1-x^2)(1-x^4)(1-x^6)\cdots}{(1-x)(1-x^2)(1-x^3)(1-x^4)(1-x^5)(1-x^6)\cdots}.$$
- Every **even** factor $(1 - x^{2m})$ in the numerator cancels the matching even factor in the denominator, leaving only the **odd** denominators:
  $$\boxed{\;D(x) = \frac{1}{(1-x)(1-x^3)(1-x^5)\cdots} = \prod_{m=0}^{\infty} \frac{1}{1 - x^{2m+1}} = O(x).\;}$$

Because their formal power series are identical, $[x^n]D(x) = [x^n]O(x)$ for **every** $n \ge 0$! (Checked in `generating-functions-lab.py` up to $n = 20$: both give $10$ at $n = 10$ and $64$ at $n = 20$.)

> [!info] Beyond syllabus — Nonlinear convolution (Catalan numbers) and Exponential Generating Functions
> Recall from §2 that multiplying two OGFs computes the convolution $\sum_{k=0}^n a_k b_{n-k}$. That works even when a recurrence is **nonlinear**! The **Catalan numbers** $C_n$ (counting full binary trees with $n+1$ leaves, valid pairs of $n$ parentheses, or triangulations of an $(n+2)$-gon) satisfy $C_0 = 1$ and $C_{n+1} = \sum_{k=0}^{n} C_k C_{n-k}$ (splitting a tree into a left subtree of size $k$ and a right subtree of size $n-k$). Recognising the RHS as $[x^n]\,C(x)^2$ immediately gives the quadratic equation
> $$C(x) = 1 + x\,C(x)^2 \implies C(x) = \frac{1 - \sqrt{1 - 4x}}{2x}$$
> (choosing the minus sign so $C(0) = 1$ stays finite). Expanding $\sqrt{1 - 4x}$ with [[Binomial Series]] yields $C_n = \frac{1}{n+1}\binom{2n}{n}$ (`1, 1, 2, 5, 14, 42, 132, 429, ...`).
>
> When the objects you count are **labelled** (order matters, like counting permutations or derangements), dividing each coefficient by $n!$ forms an **exponential generating function** $\hat{A}(x) = \sum_{n \ge 0} a_n \frac{x^n}{n!}$, whose product automatically supplies the binomial factor $\binom{n}{k}$ needed to interleave two labelled sets!

---

## Where this is the working tool

- **Probability and branching processes:** Restrict $a_n = P(X=n)$ so $A(1) = 1$ and you are holding a **probability generating function** ([[Probability Generating Functions]]). Independent sums multiply ($G_{X+Y} = G_X G_Y$), expectations differentiate ($E(X) = G_X'(1)$), and epidemiologists solve $q = G(q)$ to compute the extinction probability of an outbreak.
- **Fast polynomial multiplication & signal processing (FFT):** Because multiplying two generating functions *is* discrete convolution, computer scientists use the Fast Fourier Transform (built on [[Euler's Formula and De Moivre's Theorem]] and [[Fourier Series]]) to multiply degree-$n$ polynomials — and therefore compute huge combinatorial counts or audio filters — in $O(n\log n)$ instead of $O(n^2)$ time.
- **Statistical mechanics:** In physics, the **partition function** $Z(\beta) = \sum_i e^{-\beta E_i}$ is a generating function over energy microstates ([[Boltzmann's Tombstone]]): differentiating $\ln Z$ with respect to $-\beta$ extracts average energy, heat capacity, and entropy in the exact same way differentiating a PGF extracts mean and variance.

---

## Hands-on — verifying counts in Python

All six identities above — coin change, bounded sums, Sicherman dice, Fibonacci, Euler's partition theorem, and Catalan numbers — are checked by exact truncated series multiplication against brute-force loops in [`generating-functions-lab.py`](generating-functions-lab.py). Here is the 15-line engine that multiplies any two truncated generating functions:

```python
def poly_mul(a: list[int], b: list[int], max_deg: int) -> list[int]:
    out = [0] * (max_deg + 1)
    for i, ai in enumerate(a):
        if ai == 0 or i > max_deg:
            continue
        for j, bj in enumerate(b):
            if i + j > max_deg:
                break
            out[i + j] += ai * bj
    return out

def inv_one_minus_xk(k: int, max_deg: int) -> list[int]:
    return [1 if i % k == 0 else 0 for i in range(max_deg + 1)]

# Ways to make ¥10 using ¥1, ¥2, ¥5 coins: [x^10] 1/((1-x)(1-x^2)(1-x^5))
ogf = inv_one_minus_xk(1, 10)
ogf = poly_mul(ogf, inv_one_minus_xk(2, 10), 10)
ogf = poly_mul(ogf, inv_one_minus_xk(5, 10), 10)
print("Ways to make 10 yuan:", ogf[10])  # -> 10
```

---

## Worked examples

### Example 1: Bounded fruit basket with parity constraint

In how many ways can you select **10 pieces of fruit** from a stall if you must take **at most 4 apples**, an **even number of bananas** ($0, 2, 4, \dots$), and **any number of oranges** ($0, 1, 2, \dots$)?

*Trigger:* Counting non-negative integer solutions $a + b + c = 10$ with mixed constraints (an upper bound on $a$, a parity step on $b$, unlimited $c$). *Tool:* Ordinary generating function product (§1–§2) + binomial expansion of $(1-x)^{-k}$.

**Step 1 — Encode each fruit as a generating function:**
- Apples ($0 \le a \le 4$): $1 + x + x^2 + x^3 + x^4 = \dfrac{1 - x^5}{1 - x}$.
- Bananas ($b$ even): $1 + x^2 + x^4 + \cdots = \dfrac{1}{1 - x^2}$.
- Oranges ($c \ge 0$): $1 + x + x^2 + \cdots = \dfrac{1}{1 - x}$.

**Step 2 — Multiply and simplify:**
$$F(x) = \frac{1 - x^5}{(1 - x)^2 (1 - x^2)}.$$

*Trigger:* Notice $1 - x^2 = (1 - x)(1 + x)$, or keep $(1 - x^2)^{-1} = \sum_{m \ge 0} x^{2m}$ and expand $(1 - x)^{-2} = \sum_{r \ge 0} (r + 1) x^r$ directly! *Tool:* Coefficient extraction $[x^{10}]$.

**Step 3 — Extract $[x^{10}]F(x)$ cleanly:**
Write $F(x) = (1 - x^5) \cdot G(x)$, where $G(x) = \dfrac{1}{(1-x)^2}\cdot\dfrac{1}{1-x^2}$.
Then $[x^n]G(x) = \sum_{2m \le n} (n - 2m + 1)$:
- For $n = 10$: $m \in \{0, 1, 2, 3, 4, 5\}$ gives $11 + 9 + 7 + 5 + 3 + 1 = 36$.
- For $n = 5$: $m \in \{0, 1, 2\}$ gives $6 + 4 + 2 = 12$.

Finally, $[x^{10}]F(x) = [x^{10}]G(x) - [x^{5}]G(x) = 36 - 12 = \mathbf{24}$.

*(Quick sanity check: for $a \in \{0, 1, 2, 3, 4\}$, $b + c = 10 - a$ with $b$ even has $\lfloor (10-a)/2 \rfloor + 1$ choices: $6 + 5 + 5 + 4 + 4 = 24$. Matches!)*

---

### Example 2: Solving a second-order linear recurrence via generating functions

Find an explicit closed-form formula for the sequence defined by $a_0 = 1,\; a_1 = 4$, and

$$a_n = 5a_{n-1} - 6a_{n-2} \qquad (n \ge 2).$$

*Trigger:* Constant-coefficient linear recurrence with initial values $a_0, a_1$. *Tool:* Generating function $A(x) = \sum_{n \ge 0} a_n x^n$ + [[Partial Fractions]] (§4).

**Step 1 — Multiply by $x^n$ and sum from $n = 2$ to $\infty$:**
$$\sum_{n=2}^{\infty} a_n x^n = 5x \sum_{n=2}^{\infty} a_{n-1} x^{n-1} - 6x^2 \sum_{n=2}^{\infty} a_{n-2} x^{n-2}.$$

**Step 2 — Express each sum in terms of $A(x)$, peeling off $a_0 = 1$ and $a_1 = 4$:**
$$A(x) - 1 - 4x = 5x\,(A(x) - 1) - 6x^2 A(x).$$

**Step 3 — Collect $A(x)$ terms and solve:**
$$A(x)(1 - 5x + 6x^2) = 1 - x \implies A(x) = \frac{1 - x}{(1 - 2x)(1 - 3x)}.$$

**Step 4 — Partial fractions and geometric expansion:**
*Trigger:* Distinct linear factors $(1 - 2x)(1 - 3x)$ in the denominator. *Tool:* Cover-up method ([[Partial Fractions]]).
$$\frac{1 - x}{(1 - 2x)(1 - 3x)} = \frac{P}{1 - 2x} + \frac{Q}{1 - 3x}.$$
- Put $x = \frac{1}{2}$: $P = \dfrac{1 - 1/2}{1 - 3/2} = \dfrac{1/2}{-1/2} = -1$.
- Put $x = \frac{1}{3}$: $Q = \dfrac{1 - 1/3}{1 - 2/3} = \dfrac{2/3}{1/3} = 2$.

Therefore
$$A(x) = \frac{2}{1 - 3x} - \frac{1}{1 - 2x} = \sum_{n=0}^{\infty} \left(2 \cdot 3^n - 2^n\right) x^n \implies \boxed{\;a_n = 2 \cdot 3^n - 2^n.\;}$$

*(Check: $n=0 \to 2 - 1 = 1$; $n=1 \to 6 - 2 = 4$; $n=2 \to 18 - 4 = 14$, matching $5(4) - 6(1) = 14$!)*

---

## Check your understanding

1. Write down the closed-form ordinary generating function (do not expand) for the number of ways to pay $n$ yuan using **at most three** ¥1 coins, **at least one** ¥2 coin, and **any number** of ¥5 coins.
2. What sequence does $A(x) = \dfrac{1}{(1-x)^2}$ generate, and why does multiplying *any* generating function $B(x)$ by $\dfrac{1}{1-x}$ produce the **prefix sums** $b_0,\; b_0+b_1,\; b_0+b_1+b_2,\;\dots$?
3. In Example 2, why did we write $5x(A(x) - 1)$ on the RHS instead of $5x\,A(x)$? What happens to $a_1$ if you forget to subtract $a_0$?
4. Use generating functions to prove **Vandermonde's identity**: $\sum_{k=0}^{r} \binom{m}{k}\binom{n}{r-k} = \binom{m+n}{r}$.

> [!success]- Check your reasoning
> 1. **At most three ¥1:** $1 + x + x^2 + x^3 = \dfrac{1-x^4}{1-x}$; **at least one ¥2:** $x^2 + x^4 + x^6 + \cdots = \dfrac{x^2}{1-x^2}$; **unlimited ¥5:** $\dfrac{1}{1-x^5}$. Product: $\dfrac{x^2(1-x^4)}{(1-x)(1-x^2)(1-x^5)}$.
> 2. $(1-x)^{-2} = \sum_{n \ge 0} (n+1)x^n$, generating $1, 2, 3, 4, \dots$. Multiplying $B(x)$ by $\frac{1}{1-x} = 1 + x + x^2 + \cdots$ convolves $(b_k)$ with the all-ones sequence $(1, 1, 1, \dots)$, so $[x^n]\frac{B(x)}{1-x} = \sum_{k=0}^{n} b_k \cdot 1 = b_0 + b_1 + \cdots + b_n$ — the running prefix sum!
> 3. Because the recurrence starts at $n = 2$, the sum $\sum_{n=2}^{\infty} a_{n-1} x^{n-1} = a_1 x + a_2 x^2 + \cdots$ is missing its $n=0$ term $a_0 = 1$. Forgetting to subtract $a_0$ silently changes the initial condition $a_1$ (giving $A(x) = \frac{1+4x}{(1-2x)(1-3x)}$ instead of $\frac{1-x}{(1-2x)(1-3x)}$, which produces $a_1 = 9 \ne 4$).
> 4. Start from the polynomial identity $(1 + x)^m (1 + x)^n = (1 + x)^{m+n}$. Extract $[x^r]$ from both sides: the RHS gives $\binom{m+n}{r}$, while multiplying the binomial expansions on the LHS gives the convolution $\sum_{k=0}^{r} \binom{m}{k}\binom{n}{r-k}$. Both equal $[x^r](1+x)^{m+n}$, QED!

---

## Common Misconceptions

### 1. "I have to plug in a value for $x$ (or solve for $x$)."

Almost never. In combinatorial generating functions, $x$ is a **formal placeholder** whose exponent tracks size or total weight. You manipulate $A(x)$ algebraically and read off the **coefficient** $[x^n]A(x)$ — solving $A(x) = 0$ does not give you counts.

### 2. "A generating function like $\sum_{n \ge 0} n!\,x^n$ is invalid because it diverges for every $x \ne 0$."

As a **formal power series**, $\sum n!\,x^n$ is completely legal — addition, multiplication, and formal differentiation operate purely on the coefficient list without ever evaluating a limit. Convergence only matters if you switch hats and plug in a numeric value for $x$ (as in calculus or analytic asymptotics).

### 3. "Multiplying two OGFs counts ordered pairs of *labelled* objects."

Multiplying two OGFs counts combinations where choices add up to $n$ and internal rearrangements are **unlabelled** (coins, identical balls, partitions). If the objects carry distinct labels $1, 2, \dots, n$ that can be interleaved in $\binom{n}{k}$ ways, you need **exponential generating functions** $\sum a_n \frac{x^n}{n!}$ instead.

### 4. "When converting a recurrence to $A(x)$, just replace $a_{n-1}$ by $xA(x)$."

Always check the starting index of the sum! If the recurrence holds for $n \ge 2$, then $\sum_{n=2}^{\infty} a_{n-1} x^n = x\,(A(x) - a_0)$ and $\sum_{n=2}^{\infty} a_n x^n = A(x) - a_0 - a_1 x$. Dropping those peeled-off initial terms is the single most common algebra error when solving recurrences.

---

## Exam Notes

### A-Level Further Mathematics (Cambridge 9231 FS §4.5)

- Among the major international syllabuses, **Cambridge 9231 Further Probability & Statistics (§4.5)** examines the **probabilistic specialisation** — **Probability Generating Functions** $G_X(t)$ (covered in full with MF19 formulas in [[Probability Generating Functions]]; Edexcel IAL lists $G(t)$ only in its notation appendix and OxAQA 9660's shared formula booklet carries a Further-only page). Combinatorial generating functions supply the broader foundation: why multiplication means independent addition (convolution), why partial fractions unlock closed forms, and how series coefficients encode counts.

### Competitions & University Bridge (AMC / AIME / BMO / STEP / Discrete Mathematics)

- Combinatorial generating functions are a high-leverage competition and first-year discrete-maths technique for bounded integer sums, parity-restricted counting, linear recurrences, partitions, and Catalan structures.

### Where it is *not* examined

- **Cambridge 0580 / 0606 / 9709 / 9231 Pure (FP1, FP2):** Not examined (only 9231 Further Statistics §4.5 tests PGFs).
- **OxAQA 9260:** Not examined.
- **IB Mathematics AA & AI (SL & HL):** Not examined.
- **AP Calculus AB & BC:** Not examined (Taylor/Maclaurin series appear analytically in [[Maclaurin Series]], not as combinatorial counting tools).

---

## Connections

- **Builds on:** [[Counting Problems]] — Stars and Bars and bounded sums unified by $(1-x)^{-k}$; [[Binomial Series]] — negative-index expansions $(1-x)^{-k}$ and $\sqrt{1-4x}$; [[Arithmetic and Geometric Progressions]] — $\frac{1}{1-x}$ as the bedrock atom; [[Partial Fractions]] — inverting rational generating functions into closed forms; [[Sequences]] — recurrence relations and indexing.
- **Probabilistic & analytical siblings:** [[Probability Generating Functions]] — the $A(1) = 1$ specialisation examined on A-Level Further Statistics; [[Maclaurin Series]] — the analytic view where convergence and derivatives dominate; [[Permutations and Combinations]] & [[Binomial Theorem]] — finite polynomial counting (`Vandermonde's identity`).
- **Story & cross-domain bridges:** [[Ramanujan and Hardy]] — integer partitions $p(n)$, Euler's product $\prod(1-x^k)^{-1}$, and Ramanujan's congruences; [[Fourier Series]] — FFT fast polynomial multiplication / convolution; [[Boltzmann's Tombstone]] — statistical mechanics partition functions as physical generating functions.
- **For Further Maths students:** [[MF19 Reference (9231)]] — lists the PGF formulas given on the Further Statistics exam sheet; combinatorial generating functions themselves are enrichment beyond MF19.

---

## LaTeX Reference

| Symbol | LaTeX | Notes |
|---|---|---|
| $[x^n]A(x)$ | `[x^n]A(x)` | Coefficient of $x^n$ in formal power series $A(x)$ |
| $\dbinom{n+k-1}{k-1}$ | `\dbinom{n+k-1}{k-1}` | Stars-and-bars binomial coefficient from $(1-x)^{-k}$ |
| $\prod_{k=1}^{\infty}$ | `\prod_{k=1}^{\infty}` | Infinite product (Euler's partition generating function) |
| $\phi = \frac{1+\sqrt{5}}{2}$ | `\phi = \frac{1+\sqrt{5}}{2}` | Golden ratio root in Binet's Fibonacci formula |
