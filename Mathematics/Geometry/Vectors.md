---
chinese: 向量 (xiàngliàng)
aliases:
  - 向量
prerequisites:
  - "[[Pythagoras Theorem]]"
  - "[[Cartesian Coordinates (Vocab)]]"
  - "[[Triangles (Vocab)]]"
  - "[[Similarity]]"
leads_to:
  - "[[Vector Geometry]]"
  - "[[3D Vectors and the Scalar Product]]"
  - "[[Cross Product]]"
  - "[[Matrix]]"
  - "[[Matrix Transformations]]"
  - "[[Forces and Equilibrium]]"
  - "[[Newton's Laws of Motion]]"
  - "[[Complex Numbers]]"
  - "[[Vectors in Physics]]"
tags:
  - subject/mathematics
  - domain/geometry
  - level/IGCSE-extension
  - level/pre-IB
  - level/pre-AP
  - curriculum/OxAQA-9260
  - curriculum/Cambridge-0580
  - curriculum/Cambridge-0606
  - curriculum/Cambridge-9709
  - curriculum/IB-AA
  - curriculum/IB-AI
  - syllabus/9260-G22
  - syllabus/0580-E7-2
  - syllabus/0606-13-1
  - syllabus/0606-13-3
  - syllabus/9709-3-7
  - syllabus/9702-1-4
  - type/definition
  - type/theorem
  - type/proof
  - notation/column-vector
  - notation/bold-vector
  - notation/arrow-vector
  - notation/i-j
  - misconception/vector-vs-scalar
  - misconception/vector-equals-points
  - misconception/magnitude-is-signed
  - misconception/direction-of-minus-v
  - curriculum/Cambridge-9702
  - curriculum/OxAQA-9660
  - curriculum/Edexcel-IAL
  - type/deep
---

# Vectors 向量

## Definition

### Formal

A **vector** is a mathematical object with two pieces of information:

1. **Magnitude** — a non-negative real number (its length or size)
2. **Direction** — an orientation in space

Two vectors are **equal** when they have the same magnitude AND the same direction. Position does not matter — a vector can be slid freely without changing its identity.

A **scalar** is an ordinary number (just magnitude, no direction).

### Intuitive — An Arrow With Amnesia

Think of a vector as an arrow that has forgotten where it started. All that survives is "how long" and "which way." You can pick the arrow up, move it anywhere on the page, and as long as you don't rotate or stretch it, it's still the same vector.

This is why two parallel arrows of the same length, drawn in different places, represent the **same vector**. The arrow's starting point is just a visual handle — the mathematics lives in the displacement from start to end.

Contrast this with a **point**, which is a location, and a **scalar**, which is a bare number. A vector is a structured thing: number + arrow.

### 中文锚点

要是同学问你从教室怎么去食堂，你只说“走五十米”，他压根没法出发，非得补上“往正南走”才行。反过来，把“往正南走五十米”这条指令搬到图书馆门口去执行，起点和终点全都变了，但这条移动指令本身分毫未改。向量记下的就是这种把起点抽掉之后的“走多远、朝哪走”：两段路连着走，就是把第二支箭的起点接在第一支箭的终点上；先向东走三米再向北走四米，离出发点只有五米而不是七米，因为带方向的量相加，算的是几何位移，不是把两段路程硬加起来。

## Key Vocabulary

| English | 中文 | Notes |
|---------|------|-------|
| vector | 向量 / 矢量 | 向量 in mathematics; 矢量 (shǐliàng) in physics — identical mathematical object |
| scalar | 标量 | bare number with magnitude only, no direction |
| magnitude / modulus | 大小 / 模 | physicists say 大小; mathematicians write $\lvert \vec{a} \rvert$ and call it 模 |
| direction | 方向 | orientation in space |
| start / end (initial / terminal point) | 起点 / 终点 | start of the arrow / end of the arrow |
| zero vector | 零向量 | $\mathbf{0}$, magnitude $0$, no defined direction |
| unit vector | 单位向量 | magnitude $1$, written $\hat{\mathbf{a}}$ |
| position vector | 位置向量 | start pinned at the origin — developed in [[Vector Geometry]] |
| collinear | 共线 | lying on the same line — developed in [[Vector Geometry]] |

## Notation

Vectors are written four different ways — be comfortable reading all four and pick the form suited to your calculation.

| Convention | Example | Where it's used | Read as |
|------------|---------|-----------------|---------|
| **Bold letter** | $\mathbf{a}$, $\mathbf{v}$ | Printed textbooks, exam papers | "vector a" |
| **Arrow above** | $\vec{a}$, $\vec{AB}$ | Handwriting (can't bold a letter in pen) | "vector a" / "vector from A to B" |
| **Column vector** | $\begin{pmatrix} 3 \\ -2 \end{pmatrix}$ | Calculation, Cambridge 0580/9260 default | "three, minus two" |
| **i–j notation** | $3\mathbf{i} - 2\mathbf{j}$ | 0606, A-Level, Physics | "three i minus two j" |

The column vector $\begin{pmatrix} x \\ y \end{pmatrix}$ and the i–j form $x\mathbf{i} + y\mathbf{j}$ encode the same information. $\mathbf{i}$ is the unit vector along the $x$-axis and $\mathbf{j}$ is the unit vector along the $y$-axis.

$$\begin{pmatrix} 3 \\ -2 \end{pmatrix} = 3\mathbf{i} - 2\mathbf{j}$$

The **magnitude** of $\mathbf{a}$ is written $\lvert \mathbf{a} \rvert$ or $\lvert \vec{a} \rvert$ — absolute-value bars. An unbolded $a$ with no bars usually means a scalar.

For a directed line segment from point $A$ to point $B$:

$$\vec{AB} = \text{displacement from } A \text{ to } B$$

and the **reverse** is the negative:

$$\vec{BA} = -\vec{AB}$$

> [!warning] Notation Trap
> **OxfordAQA 9260 and Cambridge 0580 do not require $\mathbf{i}$–$\mathbf{j}$ notation** — column vectors suffice on both IGCSE papers. Cambridge 0606 and all A-Level, IB, and Physics courses use $\mathbf{i}$–$\mathbf{j}$ (and $\mathbf{k}$ in 3D) fluently, so learning the translation $\begin{pmatrix} x \\ y \end{pmatrix} \leftrightarrow x\mathbf{i} + y\mathbf{j}$ once pays off everywhere ahead.

> [!warning] Notation Trap
> $\vec{AB}$ is a **vector** (an arrow, a displacement). $AB$ with no arrow is a **length** (a scalar). Writing $\vec{AB} = 5$ is wrong — the left side is a vector, the right side is a number. Write $\lvert \vec{AB} \rvert = 5$ instead.

## Key Facts / Properties

### 1. Addition — Triangle Law (start-to-end chain)

To add two vectors $\mathbf{a}$ and $\mathbf{b}$, place the start of $\mathbf{b}$ at the end of $\mathbf{a}$. The sum $\mathbf{a} + \mathbf{b}$ is the vector from the start of $\mathbf{a}$ to the end of $\mathbf{b}$.

![[vectors-triangle-law.svg]]

In components:

$$\begin{pmatrix} a_1 \\ a_2 \end{pmatrix} + \begin{pmatrix} b_1 \\ b_2 \end{pmatrix} = \begin{pmatrix} a_1 + b_1 \\ a_2 + b_2 \end{pmatrix}$$

**Why chain them?** Think of vectors as journeys. $\mathbf{a}$ is "walk 3 east, 2 north." $\mathbf{b}$ is "walk 1 east, 4 north." Doing $\mathbf{a}$ then $\mathbf{b}$ leaves you at $(4, 6)$ from where you started — which is exactly $\mathbf{a} + \mathbf{b}$.

### 2. Addition — Parallelogram Law

If both vectors share the same starting point, complete the parallelogram. The diagonal from that shared starting point is $\mathbf{a} + \mathbf{b}$.

![[vectors-parallelogram-law.svg]]

The parallelogram law and the triangle law give the same answer — they are just two ways of drawing the same computation. Parallelogram is more symmetric (you can see both $\mathbf{a}+\mathbf{b}$ and $\mathbf{b}+\mathbf{a}$ in one picture), triangle is faster for chains of three or more vectors.

> [!info] Beyond syllabus — Why vector addition is commutative
> **Claim:** $\mathbf{a} + \mathbf{b} = \mathbf{b} + \mathbf{a}$
>
> **Proof (geometric):** Draw $\mathbf{a}$ from $O$ to $P$, then $\mathbf{b}$ from $P$ to $Q$. Now draw $\mathbf{b}$ from $O$ to $R$, then $\mathbf{a}$ from $R$ to $Q'$. Because $OP$ and $RQ'$ are copies of $\mathbf{a}$ (same length and direction) and $PQ$ and $OR$ are copies of $\mathbf{b}$, the figure $OPQR$ is a parallelogram, so $Q = Q'$. Both paths end at the same point, therefore the sums are equal. $\blacksquare$
>
> **Claim:** $(\mathbf{a} + \mathbf{b}) + \mathbf{c} = \mathbf{a} + (\mathbf{b} + \mathbf{c})$ (associativity).
>
> **Proof:** Both sides describe the journey $O \to P \to Q \to R$ where $\vec{OP} = \mathbf{a}$, $\vec{PQ} = \mathbf{b}$, $\vec{QR} = \mathbf{c}$. The bracketing just says "pause here" — the endpoint is the same. $\blacksquare$

### 3. Subtraction — "Go Back Along b"

$$\mathbf{a} - \mathbf{b} = \mathbf{a} + (-\mathbf{b})$$

To compute $\mathbf{a} - \mathbf{b}$, flip $\mathbf{b}$ (same length, opposite direction) and add.

Equivalently, if $\mathbf{a}$ and $\mathbf{b}$ share the same starting point, then $\mathbf{a} - \mathbf{b}$ is the vector **from the end of $\mathbf{b}$ to the end of $\mathbf{a}$**:

![[vectors-subtraction.svg]]

This is the single most useful picture in vector geometry. Memorise it: **subtraction points from the end of the second vector to the end of the first.**

In components:

$$\begin{pmatrix} a_1 \\ a_2 \end{pmatrix} - \begin{pmatrix} b_1 \\ b_2 \end{pmatrix} = \begin{pmatrix} a_1 - b_1 \\ a_2 - b_2 \end{pmatrix}$$

### 4. Scalar Multiplication

Multiplying a vector by a positive scalar $k$ stretches or shrinks it by factor $k$ **without changing direction**. A negative scalar additionally reverses the direction.

![[vectors-scalar-multiplication.svg]]

In components:

$$k \begin{pmatrix} a_1 \\ a_2 \end{pmatrix} = \begin{pmatrix} k a_1 \\ k a_2 \end{pmatrix}$$

Key magnitude identity:

$$\lvert k\mathbf{a} \rvert = \lvert k \rvert \cdot \lvert \mathbf{a} \rvert$$

The $\lvert k \rvert$ is necessary because magnitude is non-negative, but $k$ might be negative.

### 5. Magnitude — Pythagoras in Disguise

If $\mathbf{a} = \begin{pmatrix} x \\ y \end{pmatrix}$, then

$$\boxed{\lvert \mathbf{a} \rvert = \sqrt{x^2 + y^2}}$$

**Why?** Draw the vector from the origin to the point $(x, y)$. It is the hypotenuse of a right triangle with legs $x$ (horizontal) and $y$ (vertical). [[Pythagoras Theorem]] gives the length directly. Magnitude of a vector is **literally Pythagoras's theorem with new clothes**.

In 3D (0606, A-Level extension):

$$\lvert \mathbf{a} \rvert = \sqrt{x^2 + y^2 + z^2}$$

### 6. Unit Vectors

A **unit vector** $\hat{\mathbf{a}}$ is a vector of magnitude 1 pointing in the same direction as $\mathbf{a}$:

$$\hat{\mathbf{a}} = \frac{\mathbf{a}}{\lvert \mathbf{a} \rvert}$$

The unit vector captures the **direction only**. Any vector can be decomposed into magnitude × direction:

$$\mathbf{a} = \lvert \mathbf{a} \rvert \cdot \hat{\mathbf{a}}$$

The standard unit vectors $\mathbf{i} = \begin{pmatrix} 1 \\ 0 \end{pmatrix}$ and $\mathbf{j} = \begin{pmatrix} 0 \\ 1 \end{pmatrix}$ (and $\mathbf{k} = \begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix}$ in 3D) are the building blocks of every vector on the plane.

> [!tip] Reading signpost · 阶段停靠路标
> - **IGCSE Extended (`0580` E7.2–E7.3 / `9260` G22):** stop after **§5 Magnitude** (2D column vectors, triangle/parallelogram addition, subtraction, scalar multiples, and $\lvert\mathbf{a}\rvert = \sqrt{x^2 + y^2}$), then step to [[Vector Geometry]] for 2D geometric paths.
> - **Additional Maths (`0606` §13):** include **§6 Unit Vectors**, $\mathbf{i}$–$\mathbf{j}$ form, and **Velocity composition** below.
> - **A-Level / IB / AP BC (`9709` P3 §3.7):** read the dot-product bridge below, then continue to [[3D Vectors and the Scalar Product]].

> [!info] Beyond 0606 (in scope for 9709 P3 / A-Level / IB / AP) — The cosine rule is a dot product identity
> The [[Sine and Cosine Rules|cosine rule]] $c^2 = a^2 + b^2 - 2ab\cos C$ is really a statement about vectors. If $\mathbf{a}$ and $\mathbf{b}$ are two sides of a triangle emanating from the same starting point with angle $C$ between them, and $\mathbf{c} = \mathbf{b} - \mathbf{a}$ is the third side:
>
> $$\lvert \mathbf{c} \rvert^2 = \lvert \mathbf{b} - \mathbf{a} \rvert^2 = \lvert \mathbf{b} \rvert^2 - 2\mathbf{a}\cdot\mathbf{b} + \lvert \mathbf{a} \rvert^2 = a^2 + b^2 - 2ab\cos C$$
>
> where $\mathbf{a} \cdot \mathbf{b} = \lvert \mathbf{a} \rvert \lvert \mathbf{b} \rvert \cos C$ is the **dot product** (also called **scalar product**, in scope for 9709 P3 §3.7 / A-Level / IB). One algebraic expansion of a magnitude gives the entire law of cosines. This is the A-Level bridge waiting on the other side of Vectors.

## Where Vectors Apply — Physics and Beyond

### The vector / scalar divide

Almost every quantity in physics is either a vector or a scalar, and the notation here is the exact notation physics uses (Chinese physics calls the same object **矢量** — one mathematical tool across both subjects).

| Vector quantities (magnitude + direction) | Scalar quantities (magnitude only) |
|---|---|
| Displacement $\mathbf{s}$ | Distance $d$ |
| Velocity $\mathbf{v}$ | Speed $\lvert \mathbf{v} \rvert$ |
| Acceleration $\mathbf{a}$ | Time $t$ |
| Force $\mathbf{F}$ | Mass $m$ |
| Momentum $\mathbf{p} = m\mathbf{v}$ | Energy $E$ |
| Electric field $\mathbf{E}$, magnetic field $\mathbf{B}$ | Temperature $T$ |
| Angular velocity $\boldsymbol{\omega}$ | Charge $q$ |

The **bold/arrow vs. italic** convention in physics is exactly the maths convention — Newton's second law is $\mathbf{F} = m\mathbf{a}$ (both sides are vectors, $m$ is a scalar). A textbook writing $F = ma$ without bolding is either implicitly 1D or sloppy.

### Velocity composition (Cambridge 0606 13.4)

A boat steers at 5 m/s due north across a river whose current flows east at 3 m/s. The boat's velocity relative to the ground is

$$\mathbf{v}_{\text{ground}} = \mathbf{v}_{\text{boat}} + \mathbf{v}_{\text{current}} = \begin{pmatrix} 3 \\ 5 \end{pmatrix}$$

with speed $\sqrt{3^2 + 5^2} = \sqrt{34} \approx 5.83$ m/s and bearing $\tan^{-1}(3/5) \approx 031°$ from north. This is a direct Cambridge 0606 13.4 question — and simultaneously a GCSE/A-Level physics question. **Same vector addition, two exam papers.**

> [!tip] Deeper physics applications
> [[Forces and Equilibrium|Equilibrium]] ($\sum \mathbf{F} = \mathbf{0}$ — 力的平衡, the single most important vector application in mechanics), resolving forces into $\mathbf{i}$/$\mathbf{j}$ components, relative velocity, projectiles — these are all vector problems dressed in physics language. See [[Vectors in Physics]], [[Forces and Equilibrium]], and [[Projectile Motion]] for the full treatments. Remember: **every time you see a force, velocity, or field in physics, it IS a vector, and the operations here are the operations you use.**

## Why Vectors Matter — College and Beyond

Vectors are a **hinge topic**. Every student who continues mathematics, science, engineering, computer science, or economics will run into them over and over for the rest of their life. A partial, very incomplete list of what the next few years open up:

- **Linear algebra** — the subject that begins the moment a column vector gains a second column and becomes a [[Matrix|matrix]]. Linear algebra is *the* language of 20th-21st century mathematics. Solving systems of equations, transforming shapes, fitting lines to data — all become matrix-times-vector.
- **Computer graphics** — every pixel on screen in a 3D game or animated film is a vector transformed by a matrix. Rotations, perspective, lighting — all vectors.
- **Machine learning and AI** — a sentence becomes a vector (embedding), an image becomes a vector of pixel values, a neural network is a long chain of matrix-vector multiplications. "Similarity" between two pieces of data is the angle between their vectors (dot product). ChatGPT is, mechanically, vectors times matrices times vectors, trillions of times.
- **Physics and engineering** — forces on bridges, currents in circuits, fluid flow, quantum states — all vectors or vector fields. Chinese 高考 physics already uses vectors; university physics adds vector calculus (gradient, divergence, curl).
- **Economics and data science** — a country's economy in a given year is a vector of indicators (GDP, inflation, unemployment, ...); data science works with millions of such vectors at once.
- **Robotics** — a robot's state is a vector (position, orientation, joint angles); controlling it is linear algebra.
- **Navigation and GPS** — the phone in your pocket computes your position using vectors from four or more satellites.

In short: everything that an engineer, scientist, economist, or programmer does in the real world eventually reduces to vectors and their generalisation — matrices. **This card is the doorway.** The next card, [[Vector Geometry]], walks through it; after that, [[Matrix]] and [[Matrix Transformations]] go further.

## Special Cases

### Zero vector $\mathbf{0}$

$\mathbf{0} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}$ has magnitude 0 and **no defined direction**. Arithmetic works as expected: $\mathbf{a} + \mathbf{0} = \mathbf{a}$, $0 \cdot \mathbf{a} = \mathbf{0}$.

### Equal and opposite vectors

$\mathbf{a}$ and $-\mathbf{a}$ have the same magnitude but opposite directions. In component form, negate every entry.

### Equal vectors in different locations

$\begin{pmatrix} 2 \\ 3 \end{pmatrix}$ drawn from $(0,0)$ to $(2,3)$ is the **same vector** as $\begin{pmatrix} 2 \\ 3 \end{pmatrix}$ drawn from $(1,1)$ to $(3,4)$. The starting point does not matter; only the displacement does.

## Worked Examples

### Example 1 (IGCSE Extended): Linear combination and magnitude of column vectors

Given $\mathbf{a} = \begin{pmatrix} 4 \\ -1 \end{pmatrix}$ and $\mathbf{b} = \begin{pmatrix} -2 \\ 3 \end{pmatrix}$, compute $2\mathbf{a} - 3\mathbf{b}$ and its exact and 3 s.f. magnitude.

*Trigger:* linear combination $2\mathbf{a} - 3\mathbf{b}$ of 2D column vectors, followed by a length request. *Tool:* scale each component first, subtract component-wise, then apply Pythagoras $\lvert\mathbf{v}\rvert = \sqrt{x^2 + y^2}$ (squaring negative entries inside brackets).

$$2\mathbf{a} = \begin{pmatrix} 8 \\ -2 \end{pmatrix}, \qquad 3\mathbf{b} = \begin{pmatrix} -6 \\ 9 \end{pmatrix}$$

$$2\mathbf{a} - 3\mathbf{b} = \begin{pmatrix} 8 - (-6) \\ -2 - 9 \end{pmatrix} = \begin{pmatrix} 14 \\ -11 \end{pmatrix}$$

$$\lvert 2\mathbf{a} - 3\mathbf{b} \rvert = \sqrt{14^2 + (-11)^2} = \sqrt{196 + 121} = \boxed{\sqrt{317} \approx 17.8}.$$

### Example 2 (0606 / AS): $\mathbf{i}$–$\mathbf{j}$ components, unit vector, and scaling a direction

Given $\mathbf{a} = 3\mathbf{i} + 4\mathbf{j}$ and $\mathbf{b} = -\mathbf{i} + 2\mathbf{j}$:
(i) Find $\mathbf{a} - 2\mathbf{b}$ in component form. (ii) Find the unit vector $\hat{\mathbf{a}}$. (iii) Hence write down the vector of magnitude $15$ in the direction opposite to $\mathbf{a}$.

*Trigger:* vector arithmetic in $\mathbf{i}$–$\mathbf{j}$ basis, then "unit vector in direction of $\mathbf{a}$" and "magnitude $15$ opposite to $\mathbf{a}$". *Tool:* collect $\mathbf{i}$ and $\mathbf{j}$ coefficients separately; normalize via $\hat{\mathbf{a}} = \mathbf{a} / \lvert\mathbf{a}\rvert$; multiply $\hat{\mathbf{a}}$ by $-15$ to reverse direction and set length $15$.

- **(i)** $2\mathbf{b} = -2\mathbf{i} + 4\mathbf{j} \implies \mathbf{a} - 2\mathbf{b} = (3 - (-2))\mathbf{i} + (4 - 4)\mathbf{j} = \mathbf{5\mathbf{i}}$.
- **(ii)** $\lvert \mathbf{a} \rvert = \sqrt{3^2 + 4^2} = 5 \implies \hat{\mathbf{a}} = \dfrac{\mathbf{a}}{\lvert \mathbf{a} \rvert} = \mathbf{\tfrac{3}{5}\mathbf{i} + \tfrac{4}{5}\mathbf{j}}$. *(Check: $\sqrt{(3/5)^2 + (4/5)^2} = 1$. ✓)*
- **(iii)** Opposite direction with magnitude $15$: $-15\hat{\mathbf{a}} = -15\left(\tfrac{3}{5}\mathbf{i} + \tfrac{4}{5}\mathbf{j}\right) = \boxed{-9\mathbf{i} - 12\mathbf{j}}$.

## Check your understanding

1. Given $\vec{OA} = \begin{pmatrix} 2 \\ -5 \end{pmatrix}$ and $\vec{OB} = \begin{pmatrix} -4 \\ 3 \end{pmatrix}$ sharing the same start $O$, find $\vec{AB}$ (from $A$ to $B$) and its exact magnitude $\lvert\vec{AB}\rvert$.
2. Find the unit vector in the direction of $\mathbf{p} = 5\mathbf{i} - 12\mathbf{j}$, and hence find the vector of magnitude $26$ in the same direction as $\mathbf{p}$.
3. Under what exact geometric condition on $\mathbf{a}$ and $\mathbf{b}$ does $\lvert\mathbf{a} + \mathbf{b}\rvert = \lvert\mathbf{a}\rvert + \lvert\mathbf{b}\rvert$? What condition gives $\lvert\mathbf{a} + \mathbf{b}\rvert = 0$?

> [!success]- Check your reasoning
> 1. **$\vec{AB} = \begin{pmatrix} -6 \\ 8 \end{pmatrix}$, $\lvert\vec{AB}\rvert = 10$.** Journey from $A$ to $B$ goes back to $O$ then out to $B$: $\vec{AB} = \vec{OB} - \vec{OA} = \begin{pmatrix} -4 - 2 \\ 3 - (-5) \end{pmatrix} = \begin{pmatrix} -6 \\ 8 \end{pmatrix}$ (subtraction points from the end of $\vec{OA}$ to the end of $\vec{OB}$). Magnitude $= \sqrt{(-6)^2 + 8^2} = \sqrt{100} = 10$.
> 2. **$\hat{\mathbf{p}} = \tfrac{5}{13}\mathbf{i} - \tfrac{12}{13}\mathbf{j}$; scaled vector $= 10\mathbf{i} - 24\mathbf{j}$.** Since $\lvert\mathbf{p}\rvert = \sqrt{25 + 144} = 13$, multiplying $\hat{\mathbf{p}}$ by $26$ simply doubles $\mathbf{p}$ to $2\mathbf{p} = 10\mathbf{i} - 24\mathbf{j}$.
> 3. **$\lvert\mathbf{a} + \mathbf{b}\rvert = \lvert\mathbf{a}\rvert + \lvert\mathbf{b}\rvert$ holds if and only if $\mathbf{a}$ and $\mathbf{b}$ point in the same direction** (or at least one is $\mathbf{0}$) — no detour in the triangle. **$\lvert\mathbf{a} + \mathbf{b}\rvert = 0$ holds if and only if $\mathbf{b} = -\mathbf{a}$** (equal magnitudes, opposite directions).

## Common Misconceptions

### 1. Treating a vector like a fixed point

Writing $\mathbf{a} = (3, 2)$ and asking "where is that point on the axes?" confuses a displacement with a location.

**Fix:** Draw $\mathbf{a} = \begin{pmatrix} 3 \\ 2 \end{pmatrix}$ as an arrow of length $\sqrt{13}$ starting at $(0, 0)$, then draw the *same* $\mathbf{a}$ starting at $(2, -1)$ ending at $(5, 1)$. A free vector is identical wherever its start sits; position vectors (in [[Vector Geometry]]) are simply vectors whose start you chose to pin at the origin.

### 2. Forgetting that magnitude is non-negative

Writing $\lvert -\mathbf{a} \rvert = -\lvert \mathbf{a} \rvert$ or typing $-11^2 = -121$ instead of $(-11)^2 = +121$ inside the square root.

**Fix:** Magnitude is a length and is never negative: $\lvert -\mathbf{a} \rvert = \lvert \mathbf{a} \rvert$. Always bracket negative components when squaring.

### 3. Adding magnitudes instead of vectors

$\lvert \mathbf{a} + \mathbf{b} \rvert \ne \lvert \mathbf{a} \rvert + \lvert \mathbf{b} \rvert$ in general.

**Fix:** Test on $\mathbf{a} = \begin{pmatrix} 3 \\ 0 \end{pmatrix}$, $\mathbf{b} = \begin{pmatrix} 0 \\ 4 \end{pmatrix}$: magnitudes are $3$ and $4$, yet $\mathbf{a} + \mathbf{b} = \begin{pmatrix} 3 \\ 4 \end{pmatrix}$ has magnitude $5$, not $7$ (the **triangle inequality** $\lvert \mathbf{a} + \mathbf{b} \rvert \le \lvert \mathbf{a} \rvert + \lvert \mathbf{b} \rvert$).

### 4. Reversing $\vec{AB}$ vs $\vec{BA}$

**Fix:** Read the letters as a journey: $\vec{AB}$ starts at $A$ and ends at $B$; $\vec{BA}$ starts at $B$ and ends at $A$, so $\vec{BA} = -\vec{AB}$.

### 5. Equating a vector to a bare number

Writing "$\vec{AB} = 5$" equates an arrow on the left to a scalar on the right.

**Fix:** Put modulus bars around the vector whenever you mean its length: $\lvert \vec{AB} \rvert = 5$.

## Exam Notes

### Memorise? — per board (A-Level / IAL / 9660 / AP)

The four-board exam-strategy table for vectors at A-Level scope (basic vector arithmetic / dot product / 3D extensions). Same legend as [[Standard Integrals]]: ✅ given on booklet, 📝 must memorise, 🛠 derive, ⚪ off-syllabus. Sources: [[MF19 Reference (9709)]], [[Edexcel IAL Reference]], [[OxAQA 9660 Reference]], [[AP Calculus Reference]].

| Formula | 9709 | IAL | 9660 | AP |
|---|:---:|:---:|:---:|:---:|
| **Magnitude** $\lvert \mathbf{a} \rvert = \sqrt{a_1^2 + a_2^2 + a_3^2}$ | 📝 | 📝 | 📝 | 📝 |
| **Dot product (component)** $\mathbf{a}\cdot\mathbf{b} = a_1b_1 + a_2b_2 + a_3b_3$ | ✅ | 📝 | ✅ (via "resolved part") | ⚪ off-syllabus AB; 📝 BC |
| **Dot product (geometric)** $\mathbf{a}\cdot\mathbf{b} = \lvert\mathbf{a}\rvert\lvert\mathbf{b}\rvert\cos\theta$ | ✅ | 📝 | ✅ | ⚪ AB; 📝 BC |
| **Resolved part** of $\mathbf{a}$ in direction $\mathbf{b}$ = $\dfrac{\mathbf{a}\cdot\mathbf{b}}{\lvert\mathbf{b}\rvert}$ | 🛠 | 📝 | ✅ | ⚪ |
| **Vector equation of a line** $\mathbf{r} = \mathbf{a} + t\mathbf{d}$ | 📝 | 📝 | ✅ | 📝 BC |
| **Cartesian equation of a line** $\dfrac{x - a_1}{b_1} = \dfrac{y - a_2}{b_2} = \dfrac{z - a_3}{b_3}$ | 📝 | 📝 | ✅ | ⚪ |
| **Cross product** $\mathbf{a}\times\mathbf{b} = \lvert\mathbf{a}\rvert\lvert\mathbf{b}\rvert\sin\theta\,\hat{\mathbf{n}}$ | ⚪ 9231 only | ⚪ FP3 only | ✅ | ⚪ |
| **Cross product (determinant)** | ⚪ 9231 only | ⚪ FP3 only | ✅ | ⚪ |
| **Plane equation** $\mathbf{n}\cdot\mathbf{r} = d$ (point + normal) | 🛠 from dot product | ⚪ FP3 | ✅ | ⚪ |
| **Plane through 3 points** $\mathbf{r} = (1-\lambda-\mu)\mathbf{a} + \lambda\mathbf{b} + \mu\mathbf{c}$ | 🛠 from dot product | ⚪ FP3 | ✅ | ⚪ |
| **Section formula** $\dfrac{\mu\mathbf{a} + \lambda\mathbf{b}}{\lambda + \mu}$ for AB ratio $\lambda:\mu$ | 📝 | 📝 | ✅ | ⚪ |
| **Triple scalar product** $\mathbf{a}\cdot(\mathbf{b}\times\mathbf{c})$ | ⚪ 9231 only | ⚪ FP3 only | ⚪ uni level | ⚪ |
| **2D rotation matrix** $\begin{pmatrix}\cos\theta & -\sin\theta\\ \sin\theta & \cos\theta\end{pmatrix}$ | ⚪ 9231 only | ✅ FP1 | ✅ | ⚪ |
| **3D rotation matrices** about each axis | ⚪ 9231 only | ⚪ FP3 only | ✅ | ⚪ |

> [!info] OxAQA 9660 dominates the vectors table — by a wider margin than any other topic
> Look at the column counts: 9660 gives ✅ on **eleven** rows here. MF19 gives ✅ on **two** rows (dot product, geometric form). IAL gives only **one** ✅ at Pure level (dot product, both forms). AP gives **none**. *9660 is the only board where 3D vectors, cross product, plane equations, and 3D rotations live on standard Pure rather than Further Math territory.* This is the topic where the cross-board generosity asymmetry is most extreme.
>
> **Why this matters for cross-board students:** if you're studying for IAL or 9709 *and* might do an AP exam later, the vector content you'd need to memorise for AP is roughly the *Pure-only* content of IAL or 9709 — which is mostly just dot product. The 3D / cross product / plane content is where 9660 students get free what others derive on the day.
>
> **Magnitude of a vector** is universal memorisation — appearing on no booklet, but trivially derivable from the dot product (since $\mathbf{a}\cdot\mathbf{a} = \lvert\mathbf{a}\rvert^2$). The fact that the most basic formula isn't on any sheet is one of those small ironies.

---

### OxfordAQA 9260 (IGCSE), Extension only

**Syllabus ref:** G22. The Core column is empty; the Extension column reads "understand and use vector notation; calculate, and represent graphically the sum of two vectors, the difference of two vectors and a scalar multiple of a vector; understand and use the commutative and associative properties of vector addition; solve simple geometrical problems in 2D using vector methods". So column-vector arithmetic, drawing on a grid, and short geometric arguments ([[Vector Geometry]]); no $\mathbf{i}$, $\mathbf{j}$ notation, no dot product, no 3D.

### Cambridge 0580 (IGCSE), Extended only

**Syllabus ref:** E7.2 "Vectors in two dimensions": describe a translation by a column vector, $\overrightarrow{AB}$ or $\mathbf{a}$; "Add and subtract vectors"; "Multiply a vector by a scalar". E7.3 "Magnitude of a vector": calculate $\sqrt{x^2 + y^2}$, with magnitudes denoted by modulus signs. The Core syllabus lists C7.2–C7.4 as "Extended content only"; Core meets vectors only as the translation vector of C7.1. The geometry is E7.4, in [[Vector Geometry]]. Marking: one mark per correct component in column arithmetic; magnitude typically two marks.

### Cambridge 0606 (Additional Mathematics)

**Syllabus ref:** 13.1 "Understand and use vector notation", with vectors "given in any form including $\begin{pmatrix} a \\ b \end{pmatrix}$, $\overrightarrow{AB}$, $\mathbf{p}$, $a\mathbf{i} - b\mathbf{j}$" and correct notation expected in answers; 13.3 "Find the magnitude of a vector; add and subtract vectors and multiply vectors by scalars", including "equating like vectors" and "solving problems using vector geometry, with a diagram given in more complex cases". Position and unit vectors (13.2) and velocity vectors (13.4) are in [[Vector Geometry]].

### Cambridge 9709 (A Level), Paper 3 §3.7

"Calculate the magnitude of a vector, and use unit vectors, displacement vectors and position vectors", "In 2 or 3 dimensions"; the vector equation of a line $\mathbf{r} = \mathbf{a} + t\mathbf{b}$; whether two lines are parallel, intersect or are skew; the scalar product for angles between lines and the foot of a perpendicular, where "questions may involve 3D objects such as cuboids, tetrahedra (pyramids)". "Knowledge of the vector product is not required."

### Edexcel IAL (P4), §7

7.1 vectors in two and three dimensions; 7.2 magnitude and the unit vector in the direction of $\mathbf{a}$; 7.3 addition and scalar multiplication with their geometrical interpretations; 7.4 position vectors, $\overrightarrow{OB} - \overrightarrow{OA} = \overrightarrow{AB} = \mathbf{b} - \mathbf{a}$; 7.5 distance between two points in 3D; 7.6 vector equations of lines and the parallel, intersecting or skew conditions; 7.7 the scalar product for the angle between two lines.

### Cambridge 9702 (A Level Physics), §1.4

The physics board examines vectors as scalars and vectors, addition by drawing and by calculation, and resolution into perpendicular components; the notation and arithmetic are this card's, the applications are [[Forces and Equilibrium]].

### Where this is *not* examined, and what is unverified

Cambridge 0580 Core and OxfordAQA 9260 Core do not examine vectors beyond the translation vector. AP Calculus AB has no vectors; BC's vector-valued functions (parametric curves) use only the component arithmetic here. The IB Mathematics guides are not on file, so the IB AA and AI placements recorded in this card's tags are not verified against a PDF.

## Connections

- **Parent:** [[Cartesian Coordinates (Vocab)]] — vectors live on the coordinate plane
- **Proof ingredient:** [[Pythagoras Theorem]] — magnitude $\sqrt{x^2+y^2}$ is literally the hypotenuse length
- **Proof ingredient:** [[Triangles (Vocab)]] — triangle law of addition is just "close the triangle"
- **Extensions:** [[Vector Geometry]] — position vectors, collinearity, ratio division, geometric proofs using vectors (the natural next card)
- **Extensions:** [[3D Vectors and the Scalar Product|3D Vectors]] — adding the $\mathbf{k}$ component for 0606 / A-Level
- **Application:** [[Matrix]] — a $2 \times 1$ matrix IS a column vector; matrix algebra IS vector algebra extended
- **Application:** [[Matrix Transformations]] — matrices transform position vectors to new position vectors
- **Reverse / Component:** [[Similarity]] — similar triangles are built by scaling a single vector (scalar multiplication)
- **Bridge:** [[Sine and Cosine Rules]] — the cosine rule is the magnitude of $\mathbf{b} - \mathbf{a}$ expanded
- **Physics bridge:** velocity, force, momentum, fields — all vectors. Physics notation mirrors maths notation exactly.
- **Physics bridge:** [[Forces and Equilibrium|Equilibrium]] — forces summing to zero ($\sum \mathbf{F} = \mathbf{0}$); the canonical application of vector addition in mechanics. Developed in full on that card.

---

## LaTeX Reference

| Symbol | LaTeX | Notes |
|--------|-------|-------|
| $\mathbf{a}$ | `\mathbf{a}` | Printed vector notation |
| $\vec{a}$ | `\vec{a}` | Handwritten vector notation |
| $\vec{AB}$ | `\vec{AB}` | Directed line segment from $A$ to $B$ |
| $\begin{pmatrix} x \\ y \end{pmatrix}$ | `\begin{pmatrix} x \\ y \end{pmatrix}` | Column vector |
| $\mathbf{i}, \mathbf{j}, \mathbf{k}$ | `\mathbf{i}` etc. | Standard unit vectors |
| $\hat{\mathbf{a}}$ | `\hat{\mathbf{a}}` | Unit vector in direction of $\mathbf{a}$ |
| $\lvert \mathbf{a} \rvert$ | `\lvert \mathbf{a} \rvert` | Magnitude (use `\lvert` / `\rvert` not `|` in tables) |
| $\mathbf{a} \cdot \mathbf{b}$ | `\mathbf{a} \cdot \mathbf{b}` | Dot product (A-Level) |
| $\parallel$ | `\parallel` | "is parallel to" |
| $\mathbf{0}$ | `\mathbf{0}` | Zero vector |
