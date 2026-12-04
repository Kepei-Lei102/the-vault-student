---
chinese: 变换 (biànhuàn)
aliases:
  - 变换
prerequisites:
  - "[[Cartesian Coordinates (Vocab)]]"
  - "[[Equation of a Straight Line (Vocab)]]"
  - "[[Quadrilaterals (Vocab)]]"
  - "[[Symmetry (Vocab)]]"
leads_to:
  - "[[Matrix Transformations]]"
  - "[[Graphs of Functions]]"
  - "[[Congruence]]"
  - "[[Similarity]]"
tags:
  - subject/mathematics
  - domain/geometry
  - level/IGCSE
  - curriculum/OxAQA-9260
  - curriculum/Cambridge-0580
  - syllabus/9260-G21
  - syllabus/0580-E7-1
  - type/vocabulary
  - misconception/enlargement-negative-sf
  - misconception/rotation-direction
---

# Transformations 变换

## Definition

A **transformation** maps every point in the plane to a new position according to a fixed rule. At IGCSE, there are four transformations to know, each described by specific information.

### 中文锚点

想象你在桌面上摆弄一张硬纸片，或者拿手电筒照出它的影子：不转方向、整张顺着一个箭头滑过去是**平移**（translation）；沿着一条折痕翻个面是**反射**（reflection）；拿图钉摁住桌上某一点、绕着它转过一个角度是**旋转**（rotation）；而把手电筒当成中心点，顺着光线把图形按比例投远或拉近，则是**位似放大**（英文统称 enlargement）。前三种操作就像把纸片当刚体搬来搬去，纸片的大小和各个角都分毫不变；只有缩放不一样：它从中心出发，沿每条射线把距离乘以比例系数 $k$——当 $0 < k < 1$ 时图形反而缩小，而当 $k < 0$ 时，图形会越过中心落到对面，不仅缩放，还像针孔成像那样上下颠倒。

---

> [!tip] Reading signpost · 阶段停靠路标
> - **Cambridge 0580 Core (C7.1) & OxAQA 9260 Core:** translations by column vectors, reflections in horizontal/vertical lines, rotations in $90°$ multiples, and enlargements with **positive** scale factors ($k > 0$).
> - **Cambridge 0580 Extended (E7.1) & OxAQA 9260 Extension:** add reflections in any straight line (e.g. $y = \pm x$), rotations about any centre, **negative** scale factors ($k < 0$), and combined transformations (`9260` Extension continues to [[Matrix Transformations]]).

## The Four Transformations

### 1. Translation 平移

Slides every point the same distance in the same direction. Described by a **column vector**:

$$\begin{pmatrix} a \\ b \end{pmatrix}$$

where $a$ = horizontal shift (positive = right) and $b$ = vertical shift (positive = up).

**To describe:** "Translation by the vector $\begin{pmatrix} a \\ b \end{pmatrix}$."

### 2. Reflection 反射

Flips every point across a **mirror line**. Each point and its image are equidistant from the line, on opposite sides.

**To describe:** "Reflection in the line $\_\_\_$." Common mirror lines: $x$-axis ($y = 0$), $y$-axis ($x = 0$), $y = x$, $y = -x$, or any line $x = k$ / $y = k$.

### 3. Rotation 旋转

Turns every point around a fixed **centre** by a given **angle** in a given **direction**.

**To describe — three pieces of information:**
1. **Centre** of rotation (a point)
2. **Angle** of rotation
3. **Direction** — clockwise or anticlockwise

"Rotation of $90°$ anticlockwise about the origin $(0, 0)$."

### 4. Enlargement 放大/缩小

Scales every point away from (or toward) a fixed **centre** by a **scale factor** $k$.

**To describe — two pieces of information:**
1. **Centre** of enlargement
2. **Scale factor** $k$

| Scale factor | Effect |
|---|---|
| $k > 1$ | Shape gets bigger |
| $0 < k < 1$ | Shape gets smaller (a "reduction") |
| $k < 0$ | Shape gets bigger/smaller AND inverted (rotated $180°$ through the centre) |
| $k = -1$ | Same size, rotated $180°$ — equivalent to a half-turn |

> [!warning] "Enlargement" can make things smaller
> In everyday English, "enlarge" means "make bigger." In maths, an enlargement with $0 < k < 1$ makes the shape **smaller**. And $k < 0$ flips it through the centre. The word is misleading — it just means "scaling from a centre."

---

## Key Vocabulary

| English | 中文 | Notes |
|---------|------|-------|
| transformation | 变换 | A mapping of points in the plane |
| image | 像 (xiàng) | The result after the transformation |
| object | 原像 (yuánxiàng) | The original shape before transformation |
| invariant | 不变的 (bùbiàn de) | A point or property that doesn't change |
| congruent | 全等的 | Same shape AND same size — translations, reflections, rotations produce congruent images |
| similar | 相似的 | Same shape, possibly different size — enlargements produce similar images |
| scale factor | 比例因子 / 缩放系数 | The multiplier $k$ in an enlargement |
| column vector | 列向量 (liè xiàngliàng) | Used to describe translations |
| mirror line / line of reflection | 对称轴 / 镜线 | The line a reflection flips across |
| centre of rotation | 旋转中心 | The fixed point everything rotates around |
| centre of enlargement | 放大中心 | The fixed point rays are drawn from |

---

## Describing Transformations Fully

The most common exam question: **"Describe fully the single transformation that maps A onto B."**

The word **"fully"** means you must state:

| Transformation | Required information |
|---|---|
| Translation | Vector |
| Reflection | Mirror line equation |
| Rotation | Centre, angle, direction |
| Enlargement | Centre, scale factor |

Missing any piece loses marks. And you must name the transformation type — "it moves 3 right and 2 up" without the word "translation" is incomplete.

---

## Worked Examples

### Example 1 — Enlargement with a negative scale factor

Find the image of $P(4, 3)$ under an enlargement of scale factor $k = -2$ with centre $C(2, 1)$.

*Trigger:* enlargement from a non-origin centre $(2, 1)$ with negative scale factor $k = -2$.
*Tool:* scale the displacement vector from the centre, $\overrightarrow{CP'} = k\,\overrightarrow{CP}$, then add back to $C$.

$\overrightarrow{CP} = \begin{pmatrix} 4 - 2 \\ 3 - 1 \end{pmatrix} = \begin{pmatrix} 2 \\ 2 \end{pmatrix}$, so $\overrightarrow{CP'} = -2\begin{pmatrix} 2 \\ 2 \end{pmatrix} = \begin{pmatrix} -4 \\ -4 \end{pmatrix}$ and $P' = (2 - 4,\; 1 - 4) = (-2, -3)$.

### Example 2 — Describing a single transformation in full

Triangle $A$ has vertices $(1, 2), (3, 2), (1, 5)$ and triangle $B$ has vertices $(2, 1), (2, 3), (5, 1)$. Describe fully the single transformation that maps $A$ onto $B$.

*Trigger:* congruent triangles (lengths $2$ and $3$ preserved) whose $x$- and $y$-coordinates have swapped: $(x, y) \mapsto (y, x)$, reversing orientation.
*Tool:* orientation-reversing isometry $\Rightarrow$ reflection; points where $x = y$ stay fixed, identifying the mirror line.

**Reflection in the line $y = x$.**

---

## Common Mistakes

1. **Forgetting the direction for rotation.** "$90°$ rotation about $(0,0)$" is incomplete — you must say clockwise or anticlockwise. ($180°$ is the exception — direction doesn't matter.)
2. **Negative scale factor confusion.** $k = -2$ means the image is twice the size AND on the opposite side of the centre. Students often draw it twice the size on the same side.
3. **Writing "move" instead of "translation."** The exam wants the mathematical name.
4. **Not giving the mirror line as an equation.** "Reflected in the $y$-axis" is fine, but "reflected in that diagonal line" is not — you need $y = x$ or $y = -x$ or whatever the equation is.

---

## Check your understanding

> [!success]- 1. Which of the four IGCSE transformations always produce an image **congruent** to the object, and when does an enlargement also produce a congruent image?
> **Translation, reflection, and rotation** always preserve lengths and angles, producing congruent images. An enlargement produces a congruent image if and only if $\lvert k \rvert = 1$ ($k = 1$ leaves every point fixed; $k = -1$ is equivalent to a $180°$ rotation about the centre).

> [!success]- 2. A student writes: *"Shape $A$ maps onto shape $B$ by a rotation of $90°$ clockwise."* Why does this lose a mark, and what is the missing piece?
> Every rotation description requires **three** items: the word *rotation*, the *angle + direction* ($90°$ clockwise), and the **centre of rotation** (e.g. "about $(0, 0)$"). Without the centre, infinitely many different rotations match the sentence.

---

## Exam Notes

### OxAQA 9260 / Cambridge 0580

**Syllabus ref:** G21 (9260) / C7.1 and E7.1 (0580). 0580 Core: reflection in a vertical or horizontal line; rotation through multiples of 90° about the origin, a vertex or the midpoint of an edge; enlargement with positive and fractional scale factors only; translation by a column vector. 0580 Extended: reflection in any straight line, rotation about any centre, and **negative** scale factors; questions may combine transformations. 9260 Core uses positive scale factors and asks which properties each transformation preserves; 9260 Extension adds combined transformations and fractional and negative scale factors. "Describe fully" questions are worth 2–3 marks and appear on almost every paper. Representing transformations by $2 \times 2$ matrices ([[Matrix Transformations]]) is 9260 Extension content; neither 0580 nor 0606 includes matrices.

---

## Connections

- **Prerequisite:** [[Cartesian Coordinates (Vocab)]] — transformations are described on the coordinate plane
- **Prerequisite:** [[Equation of a Straight Line (Vocab)]] — mirror lines are equations of lines
- **Leads to:** [[Matrix Transformations]] — reflections, rotations, and enlargements can all be represented as $2 \times 2$ matrices
- **Leads to:** [[Graphs of Functions]] — graph transformations ($y = f(x-a)$, $y = -f(x)$, etc.) are the function-world analogue of geometric transformations
- **Parallel:** [[Quadrilaterals (Vocab)]] — symmetry properties of quadrilaterals are described via reflections and rotations
