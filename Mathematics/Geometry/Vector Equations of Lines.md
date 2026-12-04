---
chinese: 直线的向量方程 (zhíxiàn de xiàngliàng fāngchéng)
aliases:
  - 直线的向量方程
prerequisites:
  - "[[3D Vectors and the Scalar Product]]"
  - "[[Vectors]]"
  - "[[Vector Geometry]]"
  - "[[Simultaneous Equations (Vocab)]]"
leads_to:
  - "[[Planes in 3D]]"
tags:
  - subject/mathematics
  - domain/geometry
  - domain/linear-algebra
  - level/A-Level
  - level/pre-IB
  - curriculum/IB-AA
  - syllabus/9709-3-7
  - syllabus/9231-1-6
  - type/technique
  - notation/vector
  - notation/parametric
  - notation/symmetric-form
  - misconception/mixing-position-and-direction
  - misconception/forgetting-third-equation
  - misconception/wrong-angle-convention
  - misconception/foot-of-perpendicular-setup
  - curriculum/Cambridge-9709
  - curriculum/Cambridge-9231
  - type/deep
---

# Vector Equations of Lines 直线的向量方程

## Definition

### Formal

A **line in 3D space** can be specified by a single point on the line plus a direction. If $\mathbf{a}$ is the position vector of a known point on the line, and $\mathbf{d}$ is a non-zero direction vector along the line, then the **vector equation of the line** is

$$\boxed{\;\mathbf{r} = \mathbf{a} + t\,\mathbf{d}, \qquad t \in \mathbb{R}\;}$$

The parameter $t$ ranges over all real numbers; each value of $t$ gives the position vector $\mathbf{r}$ of a different point on the line. The line is the *set* of all such $\mathbf{r}$.

Equivalently, writing $\mathbf{r} = (x, y, z)^T$, $\mathbf{a} = (a_1, a_2, a_3)^T$, $\mathbf{d} = (d_1, d_2, d_3)^T$, the **parametric form**:

$$x = a_1 + t\,d_1, \qquad y = a_2 + t\,d_2, \qquad z = a_3 + t\,d_3.$$

### Intuitive

A line in 3D doesn't have a single equation like $y = mx + c$ does in 2D, because *two* numbers ($x$ and $y$) collapse to one constraint ($y - mx - c = 0$), but in 3D you have *three* coordinates and need *two* simultaneous constraints to pin down a line. So instead of an implicit equation, we use a **parametric** description: "start at $\mathbf{a}$, walk for time $t$ in direction $\mathbf{d}$."

This is, geometrically, the way a particle traces out its trajectory under constant velocity — and that's no coincidence. The vector equation of a line is just *uniform straight-line motion* viewed as a curve.

Two natural questions immediately follow:

1. **Given two points $A$ and $B$, what's the vector equation of the line through them?** Take $\mathbf{a} = \vec{OA}$ as the "start" and $\mathbf{d} = \vec{AB} = \mathbf{b} - \mathbf{a}$ as the direction. (See [[Vector Geometry]] for the master identity $\vec{AB} = \mathbf{b} - \mathbf{a}$.) Equation: $\mathbf{r} = \mathbf{a} + t(\mathbf{b} - \mathbf{a})$.
2. **How do two lines relate in 3D?** Three categories: **parallel**, **intersecting**, or **skew**. The third is a 3D-only phenomenon — two lines that neither meet nor run alongside each other, just pass by in space. Distinguishing among the three is §2 below and the central exam-question shape.

### 中文锚点

在平整的教室地面上画两条不平行的粉笔线，它们迟早会相交于一点；可抬头看看天空里两条飞机拉出的航迹：就算航向不同，它们绝大多数时候也只是一上一下、隔着几千米各飞各的。因为在三维空间里多了一个高度坐标，一个三元一次方程切出来的是一整张平面，而不是一条细线；要想干净利落地描出一条空间直线，最自然的办法是模仿匀速飞行：先指定起点 $\mathbf{a}$，再指定方向向量 $\mathbf{d}$，走 $t$ 步就落在 $\mathbf{r} = \mathbf{a} + t\mathbf{d}$。判断两条不平行的空间直线是否真的相交，光把地面投影的 $x$、$y$ 对上远远不够——还得让一条线上的某个 $t$ 和另一条线上的某个 $s$，在高度 $z$ 上也严丝合缝地吻合，它们才算相交；只要有一个坐标没对上，两条线就成了三维世界独有的**异面直线**（skew lines）。

---

> [!tip] Reading signpost · 阶段停靠路标
> - **Cambridge 9709 Paper 3 (§3.7):** read **§1–§5** in full (parametric/vector form $\mathbf{r} = \mathbf{a} + t\mathbf{d}$, parallel/intersecting/skew classification with the 3rd-component check, acute angle via $\lvert\mathbf{d}_1\cdot\mathbf{d}_2\rvert$, and foot of perpendicular); skip symmetric form and **Beyond Syllabus** planes/cross-products.
> - **Cambridge 9231 FP1 (§1.6) & IB AA HL (Topic 3):** read the entire page including symmetric form and **Beyond Syllabus**, then continue directly to [[Planes in 3D]].

## §1 Vector Equation of a Line

### From a point and a direction

Given a point $A$ with position vector $\mathbf{a}$ and a direction vector $\mathbf{d} \neq \mathbf{0}$:

$$\mathbf{r} = \mathbf{a} + t\mathbf{d}.$$

At $t = 0$: $\mathbf{r} = \mathbf{a}$ (you're at $A$). At $t = 1$: $\mathbf{r} = \mathbf{a} + \mathbf{d}$ (one step along the direction). At negative $t$: you're walking backwards.

![[vector-line-anatomy.svg|640]]

**Non-uniqueness.** The same line has *infinitely many* vector equations — pick any other point on the line as the "start," or scale the direction vector by any non-zero constant. Two equations $\mathbf{r} = \mathbf{a}_1 + t\mathbf{d}_1$ and $\mathbf{r} = \mathbf{a}_2 + s\mathbf{d}_2$ describe the same line iff $\mathbf{d}_2 = k\mathbf{d}_1$ (parallel directions) *and* $\mathbf{a}_2 - \mathbf{a}_1$ is parallel to $\mathbf{d}_1$ (the shift between starting points is along the line).

### From two points

Given points $A$ and $B$ with position vectors $\mathbf{a}, \mathbf{b}$: take the direction $\mathbf{d} = \mathbf{b} - \mathbf{a} = \vec{AB}$. The vector equation:

$$\mathbf{r} = \mathbf{a} + t(\mathbf{b} - \mathbf{a}).$$

At $t = 0$: at $A$. At $t = 1$: at $B$. So the segment $AB$ corresponds to $t \in [0, 1]$, and the full line corresponds to $t \in \mathbb{R}$.

### Parametric form

Expanding componentwise:

$$x = a_1 + t\,d_1, \quad y = a_2 + t\,d_2, \quad z = a_3 + t\,d_3.$$

Each component is a linear function of $t$. Three scalar equations sharing the single parameter $t$.

### Cartesian / symmetric form

Solve each component for $t$ (assuming all $d_i \neq 0$):

$$t = \dfrac{x - a_1}{d_1} = \dfrac{y - a_2}{d_2} = \dfrac{z - a_3}{d_3}.$$

This is the **symmetric form** — two equations (chaining three equal ratios), no parameter. Useful when you want a closed system of constraints; less useful when one of the $d_i = 0$ (in which case the corresponding component is constant, $x = a_1$ say, and the symmetric form is broken).

For 9709 P3 the parametric form is standard. Symmetric form appears in IB AA HL and university-level treatments.

### Worked example — line through two points

Find the vector equation of the line through $A(1, -2, 3)$ and $B(4, 0, -1)$.

*Trigger:* two points $A, B$ are given, with no direction vector stated explicitly.
*Tool:* take $\mathbf{a} = \vec{OA}$ as the start position and $\mathbf{d} = \vec{AB} = \mathbf{b} - \mathbf{a}$ as the direction vector, then assemble $\mathbf{r} = \mathbf{a} + t\mathbf{d}$.

Direction $\mathbf{d} = \vec{AB} = (4-1,\; 0-(-2),\; -1-3) = (3, 2, -4)$.

Vector equation: $\mathbf{r} = \begin{pmatrix} 1 \\ -2 \\ 3 \end{pmatrix} + t\begin{pmatrix} 3 \\ 2 \\ -4 \end{pmatrix}$.

Parametric form: $x = 1 + 3t$, $y = -2 + 2t$, $z = 3 - 4t$.

Symmetric form: $\dfrac{x - 1}{3} = \dfrac{y + 2}{2} = \dfrac{z - 3}{-4}$.

---

## §2 Parallel, Intersecting, Skew — The Line-Line Classification

In 3D space, two lines can be in one of four positional relationships:

| Configuration | Direction vectors | Algebraic test |
|---|---|---|
| **Coincident** (same line) | $\mathbf{d}_2 = k\mathbf{d}_1$ | share at least one point — equate parametric forms, solution exists |
| **Parallel** (distinct lines, same direction) | $\mathbf{d}_2 = k\mathbf{d}_1$ | share no points — equate parametric forms, system inconsistent |
| **Intersecting** | $\mathbf{d}_2 \not\propto \mathbf{d}_1$ | share exactly one point — equate parametric forms, *unique* solution |
| **Skew** | $\mathbf{d}_2 \not\propto \mathbf{d}_1$ | share no points — equate parametric forms, system inconsistent |

**The 3D-only feature is skew.** In 2D, two non-parallel lines *must* intersect (they live in the same plane, and any two non-parallel lines in a plane meet). In 3D, there's a third option: they can pass each other in space without meeting. Think of two airplane flight paths at different altitudes that cross above the same point on the ground — they never touch in 3D space.

![[line-pair-classification.svg|900]]

### The decision procedure

Given $L_1: \mathbf{r} = \mathbf{a}_1 + t\mathbf{d}_1$ and $L_2: \mathbf{r} = \mathbf{a}_2 + s\mathbf{d}_2$ (note the *different* parameter names — using the same parameter is a common error):

**Step 1: parallel check.** Are $\mathbf{d}_1$ and $\mathbf{d}_2$ parallel? Try to find $k$ with $\mathbf{d}_2 = k\mathbf{d}_1$ (compare ratios of components).
- **If parallel:** test whether $\mathbf{a}_2 - \mathbf{a}_1$ is also parallel to $\mathbf{d}_1$ — if yes, lines are coincident (same line); if no, lines are parallel but distinct.

**Step 2: intersection test (when not parallel).** Set $\mathbf{a}_1 + t\mathbf{d}_1 = \mathbf{a}_2 + s\mathbf{d}_2$. Componentwise this gives **three equations in two unknowns** $(t, s)$. Solve any two of them for $(t, s)$, then **substitute into the third equation** to check consistency.
- **If consistent:** lines intersect at the unique point given by $\mathbf{a}_1 + t\mathbf{d}_1$ (or equivalently $\mathbf{a}_2 + s\mathbf{d}_2$).
- **If inconsistent:** lines are skew.

> [!warning] The third-equation check is where marks are won and lost
> The most common 9709 P3 §3.7 trap: a student solves two of the three component equations for $(t, s)$, gets a unique answer, and concludes the lines intersect *without checking the third equation*. Two non-parallel lines in 3D *almost always* fail the third-equation check — they're almost always **skew**. **Always check all three components.** This step is usually worth 1–2 marks on its own.

### Worked example — intersecting vs skew

$L_1: \mathbf{r} = (1, 0, -1)^T + t(2, 1, 1)^T$
$L_2: \mathbf{r} = (4, 1, 0)^T + s(1, 1, -2)^T$

*Trigger:* asked to classify the positional relationship of two 3D lines with distinct parameters $t$ and $s$.
*Tool:* Step 1 ratio check on $\mathbf{d}_1, \mathbf{d}_2$; Step 2 solve two component equations for $(t, s)$ and audit the third component.

**Parallel?** $\mathbf{d}_1 = (2, 1, 1)$, $\mathbf{d}_2 = (1, 1, -2)$. Ratios $2/1, 1/1, 1/(-2)$ — not equal. Not parallel.

**Intersection test.** Equate parametric forms component by component:
- $x$: $1 + 2t = 4 + s$, so $s = 2t - 3$.
- $y$: $t = 1 + s$, so $s = t - 1$.

From the first two: $2t - 3 = t - 1 \Rightarrow t = 2, s = 1$.

**Check the $z$-equation:** $-1 + 1\cdot 2 = 1$ on the left; $0 + (-2)\cdot 1 = -2$ on the right. $1 \neq -2$. **Inconsistent.**

**Conclusion:** the lines are **skew**.

If the third equation *had* been consistent — say if $L_2$ had been $(4, 1, 3)^T + s(1, 1, -2)^T$ — then $t = 2$ would give the intersection point on $L_1$: $(1+4, 0+2, -1+2) = (5, 2, 1)$. Sanity-check by also computing the point on $L_2$ at $s = 1$: $(4+1, 1+1, 3-2) = (5, 2, 1)$. ✓

---

## §3 Angle Between Two Lines

The angle between two lines is the angle between their direction vectors — but with a twist. Lines have **no orientation**: the line through points $A$ and $B$ is the same set as the line through $B$ and $A$, so the direction vector can be taken either way. Reversing $\mathbf{d}$ flips $\theta$ to $\pi - \theta$, so the cosine flips sign.

**Convention.** Take the *acute* angle between the lines. Algebraically, use the **absolute value** of the dot product:

$$\boxed{\;\cos\theta = \dfrac{\lvert\mathbf{d}_1 \cdot \mathbf{d}_2\rvert}{\lvert\mathbf{d}_1\rvert\,\lvert\mathbf{d}_2\rvert}, \qquad 0 \leq \theta \leq 90°.\;}$$

(Compare to the angle between two *vectors* — see [[3D Vectors and the Scalar Product]] §3 — which can range over $[0°, 180°]$ and where the absolute value is **not** used. Vectors have orientation, lines don't.)

**This angle doesn't care whether the lines meet.** The formula reads only the two *direction* vectors — position never enters — so it assigns an angle to skew lines just as happily as to intersecting ones. In particular, **skew lines can be perpendicular**: $\mathbf{d}_1\cdot\mathbf{d}_2 = 0$ with no common point, like a highway overpass crossing the road beneath at right angles (the full callout lives in [[3D Vectors and the Scalar Product]] §2; what it means for the skew-distance formula is at the end of [[Planes in 3D]] §"Skew lines — the parallel-plane sandwich").

### Worked example — angle between two lines

Continuing with the lines above, find the angle between $L_1$ and $L_2$.

*Trigger:* angle between two **lines** (unoriented sets, not directed arrows), even though they are skew.
*Tool:* acute-angle dot-product formula $\cos\theta = \dfrac{\lvert\mathbf{d}_1 \cdot \mathbf{d}_2\rvert}{\lvert\mathbf{d}_1\rvert\lvert\mathbf{d}_2\rvert}$ on the direction vectors alone.

$\mathbf{d}_1 \cdot \mathbf{d}_2 = 2\cdot 1 + 1\cdot 1 + 1\cdot(-2) = 2 + 1 - 2 = 1.$

$\lvert\mathbf{d}_1\rvert = \sqrt{4+1+1} = \sqrt{6}$, $\lvert\mathbf{d}_2\rvert = \sqrt{1+1+4} = \sqrt{6}$.

$\cos\theta = \dfrac{|1|}{\sqrt{6}\cdot\sqrt{6}} = \dfrac{1}{6}$, so $\theta = \arccos(1/6) \approx 80.4°$. ✓ within $[0°, 90°]$.

> [!info] Lines don't have direction; vectors do
> The reason for the absolute value in the line-angle formula but *not* in the vector-angle formula is that **lines are sets, not arrows**. The line $\{(1+2t, t, -1+t) : t \in \mathbb{R}\}$ is the same set whether you parametrise with $t$ or with $-t$ — you'd just be walking the line backwards. So the direction vector $\mathbf{d}$ and its negative $-\mathbf{d}$ describe the same line, and the angle between two lines must be the same whether you flip either direction. Taking $\lvert\cos\rvert$ enforces this.

---

## §4 Foot of Perpendicular and Distance from a Point to a Line

Standard 9709 P3 §3.7 extension question: given a point $P$ (not on a line $L$) and the line $L: \mathbf{r} = \mathbf{a} + t\mathbf{d}$, find:

1. The **foot of the perpendicular** from $P$ to $L$ — the point $F$ on $L$ closest to $P$.
2. The **perpendicular distance** $\lvert PF\rvert$ from $P$ to $L$.

### The perpendicularity condition

$F$ is the foot of perpendicular iff $\vec{PF}$ is perpendicular to the line, i.e. $\vec{PF} \cdot \mathbf{d} = 0$.

Parametrise: any point $F$ on $L$ has position vector $\mathbf{r}(t) = \mathbf{a} + t\mathbf{d}$. The displacement from $P$ to $F$ is $\vec{PF} = \mathbf{r}(t) - \mathbf{p} = (\mathbf{a} - \mathbf{p}) + t\mathbf{d}$.

Setting $\vec{PF} \cdot \mathbf{d} = 0$:

$$[(\mathbf{a} - \mathbf{p}) + t\mathbf{d}] \cdot \mathbf{d} = 0 \;\Rightarrow\; (\mathbf{a} - \mathbf{p}) \cdot \mathbf{d} + t\,(\mathbf{d}\cdot\mathbf{d}) = 0 \;\Rightarrow\; t = \dfrac{(\mathbf{p} - \mathbf{a})\cdot \mathbf{d}}{\mathbf{d}\cdot\mathbf{d}}.$$

Plug this $t$ back into $\mathbf{r}(t)$ to get the foot $F$. The distance is then $\lvert\vec{PF}\rvert = \lvert F - P\rvert$.

### Worked example

Find the foot of perpendicular from $P = (5, 1, 4)$ to the line $L: \mathbf{r} = (1, 0, -1)^T + t(2, 1, 1)^T$.

*Trigger:* closest point $F$ on a parametric line $L$ to an external point $P$.
*Tool:* write the general point $F(t) = \mathbf{a} + t\mathbf{d}$, form $\vec{PF} = \mathbf{r}(t) - \mathbf{p}$, and enforce orthogonality $\vec{PF} \cdot \mathbf{d} = 0$.

$\mathbf{p} - \mathbf{a} = (5-1, 1-0, 4-(-1)) = (4, 1, 5)$.

$(\mathbf{p} - \mathbf{a}) \cdot \mathbf{d} = 4\cdot 2 + 1\cdot 1 + 5\cdot 1 = 14$.

$\mathbf{d} \cdot \mathbf{d} = 4 + 1 + 1 = 6$.

$t = 14/6 = 7/3$.

Foot $F = \mathbf{a} + t\mathbf{d} = (1, 0, -1) + (7/3)(2, 1, 1) = (1 + 14/3,\; 7/3,\; -1 + 7/3) = (17/3,\; 7/3,\; 4/3)$.

Distance $\lvert \vec{PF}\rvert$:
$\vec{PF} = F - P = (17/3 - 5,\; 7/3 - 1,\; 4/3 - 4) = (2/3,\; 4/3,\; -8/3)$.
$\lvert\vec{PF}\rvert = \sqrt{(2/3)^2 + (4/3)^2 + (8/3)^2} = \sqrt{(4 + 16 + 64)/9} = \sqrt{84/9} = \dfrac{2\sqrt{21}}{3}$.

---

## §5 Common Misconceptions

### 1. Mixing up position vector and direction vector

A student writes the line as $\mathbf{r} = \vec{AB} + t\,\vec{OA}$ — using a direction as the starting point and the start as the direction. The result is some other line entirely.

**Fix.** The structure is *position* $+ t \cdot$ *direction*. **Position vectors** $\vec{OA}, \vec{OB}$ point from the origin to specific named points on the line. **Direction vectors** $\vec{AB} = \mathbf{b} - \mathbf{a}$ are *displacements* between two points on the line. Mentally label them when writing the equation: $\mathbf{r} = (\text{position of a point on the line}) + t \cdot (\text{direction along the line})$.

### 2. Reusing the same parameter for two lines

Writing $L_1: \mathbf{r} = \mathbf{a}_1 + t\mathbf{d}_1$ and $L_2: \mathbf{r} = \mathbf{a}_2 + t\mathbf{d}_2$ — using $t$ for both. Then equating them and trying to solve. *Wrong* — the two parameters are independent. The point where $L_1$ has parameter $t_1$ does not generally correspond to the point where $L_2$ has the same parameter value.

**Fix.** **Use different letters for different lines** — typically $t$ for $L_1$ and $s$ for $L_2$. When testing intersection, you're solving for both $t$ and $s$ simultaneously.

### 3. Forgetting the third-equation consistency check

Solving two components for $(t, s)$, getting a unique answer, and concluding "the lines intersect" without checking the third component. *Almost certainly wrong* — two non-parallel lines in 3D are skew with probability 1, intersecting only when the third equation happens to be consistent.

**Fix.** *Always check all three components.* Solve two for $(t, s)$, then verify by substituting into the third. If the third equation is consistent, lines intersect; if not, lines are skew. **This step is worth 1–2 marks on the mark scheme.**

### 4. Wrong angle convention

Writing $\cos\theta = \dfrac{\mathbf{d}_1 \cdot \mathbf{d}_2}{\lvert\mathbf{d}_1\rvert\lvert\mathbf{d}_2\rvert}$ for the angle between two *lines* (without the absolute value) and getting an obtuse angle (e.g. $130°$). The angle between two lines should be in $[0°, 90°]$.

**Fix.** **Lines need $|\cdot|$**: $\cos\theta = \dfrac{\lvert\mathbf{d}_1 \cdot \mathbf{d}_2\rvert}{\lvert\mathbf{d}_1\rvert\lvert\mathbf{d}_2\rvert}$. Vectors don't need $|\cdot|$. The difference is that lines have no orientation. Memorise the policy: *line angle → absolute value; vector angle → no absolute value*.

### 5. Setting up the foot of perpendicular wrong

Writing $\vec{PF}$ as $\mathbf{p} - \mathbf{r}(t)$ instead of $\mathbf{r}(t) - \mathbf{p}$ — or vice versa. Either is fine *as a vector*, but if you mix conventions mid-problem the sign of $t$ flips and you get a different answer.

**Fix.** *Pick one convention and stick to it.* Standard choice: $\vec{PF} = F - P = \mathbf{r}(t) - \mathbf{p}$. Then the perpendicularity condition $\vec{PF} \cdot \mathbf{d} = 0$ gives $t = \dfrac{(\mathbf{p} - \mathbf{a})\cdot \mathbf{d}}{\mathbf{d}\cdot\mathbf{d}}$.

### 6. Confusing line equation with segment

The vector equation $\mathbf{r} = \mathbf{a} + t(\mathbf{b} - \mathbf{a})$ describes the *entire line through $A$ and $B$* for $t \in \mathbb{R}$, not just the segment $AB$. The segment corresponds to $t \in [0, 1]$.

**Fix.** Read the question. *"Line through $A$ and $B$"* → $t \in \mathbb{R}$. *"Segment $AB$"* or *"line from $A$ to $B$"* → $t \in [0, 1]$. *"Ray from $A$ through $B$"* → $t \in [0, \infty)$.

---

## §6 Exam Notes

### Cambridge 9709 (A-Level)

**Syllabus refs:** Paper 3 §3.7 — *vectors*. Specifically: vector equations of lines in 3D, finding lines from a point and direction or from two points, parallel/intersecting/skew classification, angle between two lines.

**Typical question shape (10–14 marks, often as one of the long-answer questions):**
1. *Find the vector equation of the line through $A$ and $B$.* (2 marks)
2. *Show that lines $L_1$ and $L_2$ are not parallel and do not intersect (i.e. they are skew).* (4–5 marks — the intersection test with the third-equation consistency check)
3. *Find the angle between $L_1$ and $L_2$.* (3–4 marks — dot product, magnitudes, $|\cos|$ formula, $\arccos$)
4. *Find the position vector of the foot of the perpendicular from $P$ to $L_1$, and hence the perpendicular distance from $P$ to $L_1$.* (4–5 marks)

**Tip.** When asked to *show* lines are skew, both the *not parallel* check (different direction vectors, not proportional) and the *not intersecting* check (third-equation fails) are required. Mark schemes typically award marks for each step explicitly.

### Cambridge 9231 Further Pure 1 (§1.6)

FP1 assumes the entire 3D line toolkit above and extends it one dimension up: line–plane intersections and angles, the foot of a perpendicular dropped onto a *plane*, and the skew-line questions upgraded from *classify* to *measure* — the shortest distance between skew lines and an equation of their common perpendicular. The plane machinery lives at [[Planes in 3D]]; the classification procedure here — especially the third-equation consistency check — is still where every FP1 skew question starts.

### A-Level (Edexcel / AQA / OCR / MEI)

All A-Level boards include vector equations of lines in A2 Pure. Same content as 9709 P3 §3.7. Edexcel and AQA also include **equations of planes** ($\mathbf{n} \cdot (\mathbf{r} - \mathbf{a}) = 0$) and *line-plane intersection* ([[Planes in 3D]] covers the toolkit); OCR MEI Further Pure adds *plane-plane intersection* yielding a line.

### IB AA HL

**Topic 3 (Geometry and Trigonometry).** Includes the entire 3D line toolkit *plus* the equation of a plane in three forms (vector, parametric, Cartesian $ax + by + cz = d$), line-plane intersection, plane-plane intersection (the line of intersection of two planes), and angles between line-plane and plane-plane. Heavier than 9709 P3 §3.7.

AA SL does not cover 3D vector geometry.

### AP Calculus

**Not on AP Calculus AB or BC.** Vectors appear in AP Physics and in university Multivariable Calculus / Linear Algebra.

### Beyond high school — University

3D vector geometry extends to:

- **Planes** — the one-dimension-up sibling: point-normal form, distances, intersections, the skew-line sandwich. The full treatment is at [[Planes in 3D]].
- **Linear algebra** — lines and planes generalise to *affine subspaces* of $\mathbb{R}^n$. Any $k$-dimensional subspace can be written as $\mathbf{a} + \text{span}(\mathbf{d}_1, \ldots, \mathbf{d}_k)$. Lines are the $k = 1$ case.
- **Computer graphics** — every 3D model is a mesh of triangles, every triangle has three vertices each with a position vector. Lighting calculations use point-to-plane distances and ray-plane intersections (rays = lines). Real-time ray-tracing (in modern GPUs) literally solves the line-plane intersection problem millions of times per second.
- **Robotics and aerospace** — flight paths, robot arm trajectories, satellite orbits all parametrise as $\mathbf{a}(t) + t\mathbf{d}(t)$ or more general curves. The vector-equation formalism is foundational.

---

## Check your understanding

> [!success]- 1. Do $L_1: \mathbf{r} = (2, 1, 0)^T + t(1, -1, 2)^T$ and $L_2: \mathbf{r} = (1, 3, 1)^T + s(2, -1, 1)^T$ intersect, run parallel, or pass skew?
> Not parallel since $(1, -1, 2)$ is not a scalar multiple of $(2, -1, 1)$. Equating $x$ and $y$: $2 + t = 1 + 2s$ and $1 - t = 3 - s$; adding gives $3 = 4 + s \Rightarrow s = -1$, so $t = -3$. Now check $z$: on $L_1$, $0 + 2(-3) = -6$; on $L_2$, $1 + 1(-1) = 0$. Since $-6 \neq 0$, the third coordinate fails — the lines are **skew**.

> [!success]- 2. Find the acute angle between two lines with direction vectors $\mathbf{d}_1 = (1, 2, -2)^T$ and $\mathbf{d}_2 = (2, -2, 1)^T$. Why would dropping the modulus bars give the wrong answer here?
> $\mathbf{d}_1 \cdot \mathbf{d}_2 = 2 - 4 - 2 = -4$, while $\lvert\mathbf{d}_1\rvert = 3$ and $\lvert\mathbf{d}_2\rvert = 3$. Without modulus bars $\arccos(-4/9) \approx 116.4°$ gives the obtuse angle between the chosen arrows; taking $\cos\theta = \dfrac{\lvert -4 \rvert}{3 \times 3} = \dfrac49$ gives the acute angle between the **lines**: $\theta = \arccos(4/9) \approx 63.6°$.

> [!success]- 3. A student writes the line through $A(1, 0, 2)$ and $B(3, 4, 1)$ as $\mathbf{r} = (2, 4, -1)^T + t(1, 0, 2)^T$. What went wrong, and does $A$ even lie on their line?
> They swapped the **position vector** and the **direction vector**: $(2, 4, -1)^T = \vec{AB}$ is the direction, while $(1, 0, 2)^T = \vec{OA}$ is a point on the line. Setting $(2 + t, 4, -1 + 2t) = (1, 0, 2)$ immediately fails in $y$ ($4 \neq 0$), so neither $A$ nor $B$ lies on their equation. Correct form: $\mathbf{r} = (1, 0, 2)^T + t(2, 4, -1)^T$.

---

## Connections

- **Direct prerequisite:** [[3D Vectors and the Scalar Product]] — supplies 3D components, magnitudes, and the scalar product used in the angle and foot-of-perpendicular formulas.
- **Direct prerequisite:** [[Vectors]] — the 2D foundation.
- **Direct prerequisite:** [[Vector Geometry]] — for the master identity $\vec{AB} = \mathbf{b} - \mathbf{a}$ used in the "line from two points" construction.
- **Direct prerequisite:** [[Simultaneous Equations (Vocab)]] — the intersection test is a small linear system in $(t, s)$.
- **Sibling:** [[Coordinate Geometry of the Circle]] — circles in 2D use implicit Cartesian equations $(x - a)^2 + (y - b)^2 = r^2$, whereas lines in 3D use explicit parametric equations $\mathbf{r} = \mathbf{a} + t\mathbf{d}$.
- **Child:** [[Planes in 3D]] — lifts 3D coordinate geometry from lines to planes, line–plane intersections, and shortest distances between skew lines.
- **For 9709 students:** [[MF19 Reference (9709)]] — the line equation $\mathbf{r} = \mathbf{a} + t\mathbf{d}$ is printed on MF19; the acute-angle formula and the foot-of-perpendicular method must be set up from the scalar product.

---

## Beyond Syllabus

### Equation of a plane — the IB AA HL extension

A plane in 3D is specified by a point $\mathbf{a}$ on the plane and a **normal vector** $\mathbf{n}$ perpendicular to the plane. The defining condition for a point $\mathbf{r}$ to lie on the plane: $\vec{(\mathbf{r} - \mathbf{a})} \perp \mathbf{n}$, i.e.

$$\boxed{\;\mathbf{n} \cdot (\mathbf{r} - \mathbf{a}) = 0\;} \qquad \text{or equivalently} \qquad \mathbf{n}\cdot\mathbf{r} = \mathbf{n}\cdot\mathbf{a} = d.$$

The Cartesian form: if $\mathbf{n} = (n_1, n_2, n_3)$ and $d = \mathbf{n}\cdot\mathbf{a}$, then $n_1 x + n_2 y + n_3 z = d$ — a single linear equation in three variables, the natural 3D analogue of $ax + by = c$ in 2D.

Lines and planes are *complementary*: lines have one direction vector and need two equations to pin them down (or one parametric description); planes have one normal vector and need one equation (or two parametric directions). The pattern generalises: in $\mathbb{R}^n$, a $k$-dimensional affine subspace needs $n - k$ Cartesian equations or $k$ parametric directions to specify.

### Distance from a point to a plane

If $\Pi$ is a plane $\mathbf{n}\cdot\mathbf{r} = d$ and $P$ has position vector $\mathbf{p}$, the perpendicular distance is

$$\text{dist}(P, \Pi) = \dfrac{\lvert \mathbf{n}\cdot\mathbf{p} - d\rvert}{\lvert\mathbf{n}\rvert}.$$

Derivation: the foot of perpendicular from $P$ lies along the normal from $P$; parametrise $\mathbf{r} = \mathbf{p} + t\mathbf{n}$, substitute into the plane equation, solve for $t$, the distance is $\lvert t\mathbf{n}\rvert = \lvert t\rvert \lvert\mathbf{n}\rvert$.

### Line-plane intersection

Substitute the line's parametric form $\mathbf{r} = \mathbf{a} + t\mathbf{d}$ into the plane's equation $\mathbf{n}\cdot\mathbf{r} = d$:

$$\mathbf{n}\cdot(\mathbf{a} + t\mathbf{d}) = d \;\Rightarrow\; t = \dfrac{d - \mathbf{n}\cdot\mathbf{a}}{\mathbf{n}\cdot\mathbf{d}}.$$

If $\mathbf{n}\cdot\mathbf{d} \neq 0$ (line not parallel to plane), the unique solution gives the intersection point. If $\mathbf{n}\cdot\mathbf{d} = 0$ and $\mathbf{n}\cdot\mathbf{a} = d$ (line lies in plane), every $t$ is a solution. If $\mathbf{n}\cdot\mathbf{d} = 0$ but $\mathbf{n}\cdot\mathbf{a} \neq d$ (line parallel to plane, not in it), no solution.

The same trichotomy as the line-line classification: unique intersection, infinitely many (subsumed), or none (parallel/skew).

### The cross product perspective

The direction vector of the line of intersection of two planes (with normals $\mathbf{n}_1, \mathbf{n}_2$) is $\mathbf{n}_1 \times \mathbf{n}_2$ — the cross product. *That's* what the cross product is good for here: producing a vector perpendicular to two given vectors.

Cross product also lets you compute distances cleanly. **Distance from a point $P$ to a line $\mathbf{r} = \mathbf{a} + t\mathbf{d}$**:

$$\text{dist}(P, L) = \dfrac{\lvert \vec{AP} \times \mathbf{d}\rvert}{\lvert\mathbf{d}\rvert}.$$

This is the area of the parallelogram with sides $\vec{AP}$ and $\mathbf{d}$, divided by the length of $\mathbf{d}$ — i.e., the perpendicular height. Much cleaner than the foot-of-perpendicular approach for distance-only questions; equivalent for finding the foot.

### Skew lines and the common perpendicular

Two skew lines $L_1, L_2$ have a **unique common perpendicular** — a single line that meets both at right angles. The length of this common perpendicular is the *minimum distance* between the two skew lines, computable via:

$$\text{dist}(L_1, L_2) = \dfrac{\lvert (\mathbf{a}_2 - \mathbf{a}_1) \cdot (\mathbf{d}_1 \times \mathbf{d}_2) \rvert}{\lvert\mathbf{d}_1 \times \mathbf{d}_2\rvert}.$$

The numerator is the **scalar triple product**, geometrically the volume of the parallelepiped spanned by $\mathbf{a}_2 - \mathbf{a}_1, \mathbf{d}_1, \mathbf{d}_2$; the denominator is the area of the base parallelogram. Volume / area = height = distance. *Beautiful formula, IB AA HL territory.*

---

## LaTeX Reference

| Symbol | LaTeX | Notes |
|--------|-------|-------|
| $\mathbf{r} = \mathbf{a} + t\mathbf{d}$ | `\mathbf{r} = \mathbf{a} + t\mathbf{d}` | Vector equation of a line |
| $\vec{AB}$ | `\vec{AB}` | Displacement from $A$ to $B$ |
| $t \in \mathbb{R}$ | `t \in \mathbb{R}` | Parameter ranges over all reals |
| $\dfrac{x - a_1}{d_1} = \dfrac{y - a_2}{d_2} = \dfrac{z - a_3}{d_3}$ | (as written) | Symmetric (Cartesian) form |
| $\cos\theta = \dfrac{\lvert\mathbf{d}_1\cdot\mathbf{d}_2\rvert}{\lvert\mathbf{d}_1\rvert\lvert\mathbf{d}_2\rvert}$ | (as written) | Angle between two **lines** — note the $\lvert\cdot\rvert$ |
| $\mathbf{n}\cdot(\mathbf{r} - \mathbf{a}) = 0$ | `\mathbf{n}\cdot(\mathbf{r} - \mathbf{a}) = 0` | Equation of a plane (beyond syllabus) |
| $\mathbf{d}_1 \times \mathbf{d}_2$ | `\mathbf{d}_1 \times \mathbf{d}_2` | Cross product (beyond syllabus) |
