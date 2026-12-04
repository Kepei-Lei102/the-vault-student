---
chinese: 勾股定理 (gōugǔ dìnglǐ) / 毕达哥拉斯定理 (Bìdágēlāsī dìnglǐ)
aliases:
  - 勾股定理 (gōugǔ dìnglǐ)
  - 毕达哥拉斯定理
prerequisites:
  - "[[Powers and Roots (Vocab)]]"
leads_to:
  - "[[Trigonometric Ratios]]"
  - "[[Sine and Cosine Rules]]"
  - "[[3D Trigonometry]]"
  - "[[Vectors]]"
  - "[[Surds]]"
  - "[[Congruence]]"
  - "[[Geometrical Proof]]"
tags:
  - subject/mathematics
  - domain/geometry
  - level/IGCSE
  - level/pre-IB
  - level/pre-AP
  - curriculum/OxAQA-9260
  - curriculum/Cambridge-0580
  - curriculum/IB-AA
  - curriculum/IB-AI
  - syllabus/9260-G19
  - syllabus/0580-E6-1
  - type/theorem
  - notation/squared
  - misconception/c-is-always-the-longest
  - misconception/forgetting-the-square-root
  - type/deep
---

# Pythagoras' Theorem 勾股定理

## Definition

### Formal

In a **right-angled triangle**, the square of the hypotenuse equals the sum of the squares of the other two sides:

$$a^2 + b^2 = c^2$$

where $c$ is the length of the **hypotenuse** (the side opposite the right angle) and $a$, $b$ are the lengths of the other two sides.

**Converse:** If three lengths satisfy $a^2 + b^2 = c^2$, then the triangle is right-angled.

### Intuitive — Squares on the Sides

Imagine building a physical square on each side of a right-angled triangle. The area of the big square (on the hypotenuse) equals the combined area of the two smaller squares. That's it — the theorem is about **area**. The algebra $a^2 + b^2 = c^2$ is just a shorthand for this geometric fact.

This makes "squared" literal: $a^2$ IS the area of a square with side $a$ (see [[Powers and Roots (Vocab)]] for WHY the word "squared" comes from geometry).

### 中文锚点

横穿长方形草坪时直接抄对角线，这条捷径一定比沿着两条直边绕行更短，但总比任何一条边都长（$c < a + b$）；可见两条边夹成直角时，长度本身并不能直接相加。真正能严丝合缝相加的是**面积**：沿着直角三角形的三条边各自向外铺出一块正方形草皮，把两块小正方形剪拼一下，恰好能不重不漏地铺满斜边上的大正方形（$a^2 + b^2 = c^2$）。所谓把边长“平方”，字面意思就是以它为边长围出一块正方形，算它的面积——在直角这里，真正守恒下来的是这套面积账；最后开平方，不过是把拼起来的草皮面积重新折算回那条斜向捷径的长度。

### Key Vocabulary · 术语对照

| 中文 | English | Key idea |
|---|---|---|
| 勾 (gōu) | Shorter leg | The shorter side of the right angle (historically $= 3$) |
| 股 (gǔ) | Longer leg | The longer side of the right angle (historically $= 4$) |
| 弦 (xián) | Hypotenuse | The side opposite the right angle (historically $= 5$) |
| 直角三角形 (zhíjiǎo sānjiǎoxíng) | Right-angled triangle | A triangle with one $90°$ angle |
| 斜边 (xiébiān) | Hypotenuse | Literally "slanting side" — always the longest side |

> [!tip] Reading signpost · 阶段停靠路标
> - **IGCSE Core (`0580` C6.1, OxAQA `9260` G19 Core):** Focus on **Key Facts 1–4** (finding a hypotenuse or leg in 2D, Pythagorean triples, the converse right-angle test, and 2D coordinate distance) plus **Proof 1** and **Worked Examples 1–2**.
> - **IGCSE Extended & IB / A-Level (`0580` E6.1 / E6.6, `9260` G19 Ext, `IB AA/AI`):** Include **Key Fact 5 (Pythagoras in 3D)**, **Proof 3 (Similar Triangles)**, and **Worked Example 3** — applying Pythagoras twice inside cuboids, pyramids, and cones is the bridge to [[3D Trigonometry]] and 3D [[Vectors]].

> [!info] 勾三股四弦五
> The Chinese name predates Pythagoras. The *Zhoubi Suanjing* (《周髀算经》, ~1000 BCE) records the 3-4-5 relationship: 勾 = 3, 股 = 4, 弦 = 5. The theorem is called 勾股定理 in China, not 毕达哥拉斯定理, reflecting this independent discovery.

## Notation

| Symbol | Meaning | Notes |
|--------|---------|-------|
| $c$ | Hypotenuse | Always the side **opposite** the right angle — the longest side |
| $a$, $b$ | The other two sides | Sometimes called "legs" or "catheti" |
| $\square$ | Right angle marker | The small square drawn in the corner |

## Key Facts

### 1. Using the Theorem — Finding a Side

**Finding the hypotenuse:** given the two shorter sides.

$$c = \sqrt{a^2 + b^2}$$

**Example:** $a = 5$, $b = 12$ → $c = \sqrt{25 + 144} = \sqrt{169} = 13$

**Finding a shorter side:** given the hypotenuse and the other side.

$$a = \sqrt{c^2 - b^2}$$

**Example:** $c = 10$, $b = 6$ → $a = \sqrt{100 - 36} = \sqrt{64} = 8$

> [!warning] Don't forget the square root
> Students often calculate $a^2 + b^2$ and write it as the answer. The answer is $\sqrt{a^2 + b^2}$, not $a^2 + b^2$. The theorem gives you the square of the hypotenuse — you still need to take the root.

### 2. Pythagorean Triples

A **Pythagorean triple** is a set of three positive integers $(a, b, c)$ where $a^2 + b^2 = c^2$. These give "nice" answers with no surds.

| Triple | Check |
|--------|-------|
| $(3, 4, 5)$ | $9 + 16 = 25$ ✓ |
| $(5, 12, 13)$ | $25 + 144 = 169$ ✓ |
| $(8, 15, 17)$ | $64 + 225 = 289$ ✓ |
| $(7, 24, 25)$ | $49 + 576 = 625$ ✓ |

**Scaling rule:** If $(a, b, c)$ is a triple, then so is $(ka, kb, kc)$ for any positive integer $k$. So $(3, 4, 5) \to (6, 8, 10) \to (9, 12, 15) \to \ldots$

**WHY this matters in exams:** Recognising a triple saves time. If you see a right-angled triangle with sides 6 and 8, you know immediately $c = 10$ without calculation. Examiners frequently use triples (or scaled triples) to keep the arithmetic clean.

### 3. The Converse — Testing for Right Angles

The converse is just as useful as the theorem itself:

**If** $a^2 + b^2 = c^2$ (where $c$ is the longest side), **then** the triangle is right-angled.

**If** $a^2 + b^2 > c^2$, the triangle is **acute** (all angles < 90°).

**If** $a^2 + b^2 < c^2$, the triangle is **obtuse** (one angle > 90°).

**Example:** A triangle has sides 7, 10, 12. Is it right-angled?

$7^2 + 10^2 = 49 + 100 = 149$, but $12^2 = 144$. Since $149 > 144$, the triangle is **acute** (not right-angled, and no angle exceeds 90°).

### 4. Pythagoras in the Coordinate Plane — the Distance Formula

The distance between two points $(x_1, y_1)$ and $(x_2, y_2)$ IS Pythagoras:

$$d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$$

**WHY:** Draw a horizontal line from $(x_1, y_1)$ to $(x_2, y_1)$ and a vertical line up to $(x_2, y_2)$. You've made a right-angled triangle. The horizontal leg has length $\lvert x_2 - x_1 \rvert$, the vertical leg has length $\lvert y_2 - y_1 \rvert$, and the hypotenuse is the distance you want. Apply Pythagoras.

### 5. Pythagoras in 3D

For a cuboid with dimensions $l$, $w$, $h$, the space diagonal is:

$$d = \sqrt{l^2 + w^2 + h^2}$$

**WHY:** Apply Pythagoras twice. First, find the diagonal of the base: $d_{\text{base}} = \sqrt{l^2 + w^2}$. Then form a right-angled triangle with this base diagonal and the height $h$: $d = \sqrt{d_{\text{base}}^2 + h^2} = \sqrt{l^2 + w^2 + h^2}$.

This is a common 9260 Extension question: "Find the length of the space diagonal of a cuboid" or "Find the angle the space diagonal makes with the base."

## Proofs — WHY It Works

### Proof 1 — 赵爽弦图 (Zhào Shuǎng's Diagram)

This is the most elegant visual proof, from China (~3rd century CE).

![[pythagoras-proof-zhao-shuang.svg|700]]

**Construction:** Take four identical right-angled triangles with legs $a$, $b$ and hypotenuse $c$. Arrange them inside a large square of side $(a + b)$:

$$\text{Large square area} = (a + b)^2$$

The four triangles leave a tilted square of side $c$ in the middle:

$$\text{Large square area} = 4 \times \dfrac{1}{2}ab + c^2 = 2ab + c^2$$

Setting them equal:

$$(a + b)^2 = 2ab + c^2$$

$$a^2 + 2ab + b^2 = 2ab + c^2$$

$$a^2 + b^2 = c^2 \qquad \square$$

**WHY this proof is beautiful:** It uses nothing but area. No algebra was needed historically — the diagram alone makes the equality visible. The $2ab$ cancels from both sides, and what remains is the theorem. This is the proof that was known in China centuries before Pythagoras.

### Proof 2 — Rearrangement (Algebraic)

![[pythagoras-proof-rearrangement.svg|700]]

Start with the same four triangles, but arrange them differently inside a square of side $c$:

The square has area $c^2$. Remove the four triangles (total area $4 \times \dfrac{1}{2}ab = 2ab$). What remains is a square of side $(b - a)$:

$$c^2 = 2ab + (b - a)^2 = 2ab + b^2 - 2ab + a^2 = a^2 + b^2 \qquad \square$$

### Proof 3 — Similar Triangles (Euclid's Approach)

![[pythagoras-proof-similar-triangles.svg|700]]

Drop a perpendicular from the right angle to the hypotenuse, splitting the triangle into two smaller triangles. Both smaller triangles are similar to the original (AA similarity — they share an angle with the original, and both have a right angle).

From similarity:
- $\dfrac{a}{c} = \dfrac{d}{a}$ → $a^2 = cd$ (where $d$ is the projection of side $a$ onto the hypotenuse)
- $\dfrac{b}{c} = \dfrac{e}{b}$ → $b^2 = ce$ (where $e$ is the projection of side $b$)

Adding: $a^2 + b^2 = cd + ce = c(d + e) = c \cdot c = c^2 \qquad \square$

**WHY this proof matters at A-Level:** It introduces the altitude-on-hypotenuse technique, which generates two key results that appear in many problems: $a^2 = cd$ and $b^2 = ce$ (the geometric mean relationships).

> [!info] How many proofs exist?
> Over 400 distinct proofs of Pythagoras' theorem have been published, including one by US President James Garfield (using a trapezium, 1876). It is probably the most-proved theorem in all of mathematics. The diversity of proofs shows how deeply the result is woven into geometry, algebra, and analysis.

## Worked Examples

### Example 1 — Finding a shorter leg in exact surd form

An equilateral triangle has side length $10\text{ cm}$. Find its exact perpendicular height $h$.

*Trigger:* Symmetry of an equilateral triangle splits the base into two equal $5\text{ cm}$ halves at a right angle, where the known $10\text{ cm}$ side sits **opposite** the $90°$ angle. *Tool:* Shorter-side rearrangement $h = \sqrt{c^2 - b^2}$, simplified as an exact surd ([[Surds]]).

$$h = \sqrt{10^2 - 5^2} = \sqrt{100 - 25} = \sqrt{75} = \sqrt{25 \times 3} = \mathbf{5\sqrt{3}\text{ cm}}.$$

### Example 2 — Proving a right angle from coordinates

Points $A(1, 2)$, $B(5, 5)$, and $C(8, 1)$ lie in the Cartesian plane. Prove that $\triangle ABC$ is right-angled and state which vertex holds the right angle.

*Trigger:* Three vertex coordinates given and a right-angle proof requested — compute **squared** side lengths directly rather than taking premature square roots. *Tool:* Coordinate distance squared $d^2 = (x_2 - x_1)^2 + (y_2 - y_1)^2$ followed by the **converse of Pythagoras' theorem**.

$$AB^2 = (5 - 1)^2 + (5 - 2)^2 = 16 + 9 = 25, \qquad BC^2 = (8 - 5)^2 + (1 - 5)^2 = 9 + 16 = 25,$$
$$AC^2 = (8 - 1)^2 + (1 - 2)^2 = 49 + 1 = 50.$$

Since $AB^2 + BC^2 = 25 + 25 = 50 = AC^2$, by the converse of Pythagoras' theorem $\triangle ABC$ is right-angled (and isosceles), with the $90°$ angle opposite the longest side $AC$ — at vertex **$B$**.

### Example 3 — Two-step 3D space diagonal

A rectangular box measures $12\text{ cm}$ by $9\text{ cm}$ by $8\text{ cm}$ high. Show that the longest straight rod that fits inside the box has length $17\text{ cm}$.

*Trigger:* "Show that" length across a 3D cuboid — examiners require both planar right-angled triangles to be exhibited explicitly. *Tool:* Apply Pythagoras first on the horizontal $12 \times 9$ floor to get $d_{\text{base}}$, then in the vertical cross-section formed by $d_{\text{base}}$ and height $8\text{ cm}$.

1. **Floor triangle ($90°$ corner of the base):** $d_{\text{base}} = \sqrt{12^2 + 9^2} = \sqrt{144 + 81} = \sqrt{225} = 15\text{ cm}$ (a $3\times$ scaled $(3, 4, 5)$ triple).
2. **Vertical diagonal slice ($d_{\text{base}} \perp \text{height}$):** $d = \sqrt{15^2 + 8^2} = \sqrt{225 + 64} = \sqrt{289} = \mathbf{17\text{ cm}}$ (the $(8, 15, 17)$ triple).

## Where Pythagoras Is the Working Tool

- **Setting out right angles on building sites (`3-4-5` rope):** Carpenters and masons mark out a square foundation corner with three tape measurements — $3\text{ m}$ along one wall, $4\text{ m}$ along the cross-wall, and adjust the angle until the diagonal reads exactly $5\text{ m}$ (the **converse** in physical steel tape).
- **Game engines — squared-distance collision checks:** To test sixty times a second whether thousands of projectiles at $(x, y)$ have hit a circular target of radius $r$ at $(x_0, y_0)$, engines test $(x - x_0)^2 + (y - y_0)^2 \le r^2$ rather than $\sqrt{(x - x_0)^2 + (y - y_0)^2} \le r$ — keeping the exact Pythagorean area comparison while skipping thousands of expensive square-root instructions per frame.

## Common Misconceptions

### 1. Applying Pythagoras to non-right-angled triangles

**Wrong:** Using $a^2 + b^2 = c^2$ on a triangle that has no $90°$ angle.

**Fix:** Always verify the right angle first. Without one, use the cosine rule $c^2 = a^2 + b^2 - 2ab\cos C$ (see [[Sine and Cosine Rules]]).

### 2. Calling any unknown side $c$

**Wrong:** Labelling a shorter leg as $c$ and adding squares when you should subtract (or subtracting in the wrong order and getting a negative under the root).

**Fix:** $c$ is **always** the hypotenuse — the side **opposite** the right angle and the longest side of the triangle.

### 3. Forgetting to take the square root

**Wrong:** "$a^2 + b^2 = 25 + 144 = 169$, so the hypotenuse is $169$."

**Fix:** $c^2 = 169$ is the area of the square on the hypotenuse; take the root to recover length $c = \sqrt{169} = 13$.

### 4. Leaving surds unsimplified on non-calculator papers

**Wrong:** Leaving "$c = \sqrt{50}$" when exact simplest surd form is expected.

**Fix:** Factor out the largest square: $\sqrt{50} = \sqrt{25 \times 2} = 5\sqrt{2}$ (see [[Surds]]).

### 5. Skipping the base triangle in 3D "Show that" questions

**Wrong:** Writing $d = \sqrt{l^2 + w^2 + h^2}$ in one jump when asked to *show* a 3D length.

**Fix:** State the base-diagonal triangle first ($d_{\text{base}}^2 = l^2 + w^2$), then the vertical triangle ($d^2 = d_{\text{base}}^2 + h^2$).

## Check your understanding

1. A right-angled triangle has two sides of lengths $6\text{ cm}$ and $10\text{ cm}$, and the diagram is not drawn to scale. Why are there **two** possible values for the third side, and what are they?
   > [!success]- Check your reasoning
   > Until you know whether $10\text{ cm}$ is a leg or the hypotenuse, both configurations are valid:
   > - If $10\text{ cm}$ is the **hypotenuse**, the missing leg is $\sqrt{10^2 - 6^2} = \sqrt{64} = \mathbf{8\text{ cm}}$.
   > - If $6\text{ cm}$ and $10\text{ cm}$ are **both legs**, the hypotenuse is $\sqrt{6^2 + 10^2} = \sqrt{136} = \mathbf{2\sqrt{34}\text{ cm}}$ ($\approx 11.7\text{ cm}$). (Note $6\text{ cm}$ can never be the hypotenuse because $6 < 10$.)

2. A triangle has side lengths $8\text{ cm}$, $15\text{ cm}$, and $18\text{ cm}$. Without drawing it, decide whether its largest angle is acute, right, or obtuse.
   > [!success]- Check your reasoning
   > Compare $a^2 + b^2$ against the longest side squared $c^2$: $8^2 + 15^2 = 64 + 225 = 289$, whereas $18^2 = 324$. Since $a^2 + b^2 < c^2$ ($18 > 17$, stretching the $(8, 15, 17)$ right angle wider), the triangle is **obtuse**.

3. (Extended) A square-based pyramid has base side $6\text{ cm}$ and vertical height $4\text{ cm}$ directly above the centre of the base. Find the length of a sloping edge from a base corner to the apex.
   > [!success]- Check your reasoning
   > Full base diagonal $= \sqrt{6^2 + 6^2} = \sqrt{72} = 6\sqrt{2}\text{ cm}$, so the half-diagonal from a corner to the centre is $3\sqrt{2}\text{ cm}$ (squared $= 18$). With vertical height $4\text{ cm}$, the sloping edge is $\sqrt{18 + 4^2} = \sqrt{34}\text{ cm}$ ($\approx 5.83\text{ cm}$).

## Exam Notes

### OxAQA 9260 (Extension)

**Syllabus ref:** G19 — Pythagoras' theorem in 2D; Extension includes 3D figures.

- Pythagoras appears on almost every paper, either standalone or embedded in multi-step problems.
- Common question types: find a missing side, find a distance between two points, space diagonal of a cuboid, combined with trigonometry.
- Extension: 3D problems — finding lengths and angles within prisms, pyramids, and cuboids. These always involve applying Pythagoras twice (once in a face, once in a cross-section).
- The converse is testable: "Show that triangle ABC is right-angled."

### Cambridge 0580

**Syllabus refs:** **C6.1 / E6.1** "Know and use Pythagoras' theorem" (Core and Extended), and **E6.6** Pythagoras' theorem and trigonometry **in 3D** (Extended): "carry out calculations and solve problems in three dimensions using Pythagoras' theorem and trigonometry, including calculating the angle between a line and a plane".

- Paper 2 (non-calculator, Extended) and Paper 1 (non-calculator, Core): expect integer answers (Pythagorean triples) or simple surds.
- Paper 4 and Paper 3 (calculator): expect decimal answers, often combined with trigonometry.
- **3D is explicitly examined at Extended level** (E6.6): the space diagonal of a cuboid, slant heights of pyramids and cones, and the angle between a line and a plane, each by finding the right-angled triangle inside the solid and applying the theorem twice. See [[3D Trigonometry]], which owns the E6.6 row.

### AP / IB / A-Level

- **IB Mathematics AA/AI:** Pythagoras is assumed knowledge (prior learning). It underpins the distance formula, vector magnitudes, and trigonometric identities.
- **A-Level:** $\cos^2\theta + \sin^2\theta = 1$ IS Pythagoras applied to the unit circle. This identity (and the two derived from it) appears throughout A-Level Pure and Further Mathematics.
- **AP Calculus:** Arc length formula $\int \sqrt{1 + \left(\dfrac{dy}{dx}\right)^2}\, dx$ is Pythagoras applied to infinitesimal right-angled triangles along a curve — see [[Differentiation]] for the infinitesimal mindset.

> [!info] Beyond syllabus — Pythagoras meets everything
> Pythagoras' theorem is arguably the most connected result in all of mathematics. The identity $\cos^2\theta + \sin^2\theta = 1$ is Pythagoras on the unit circle. The distance formula is Pythagoras in coordinates. The magnitude of a vector $\lvert \mathbf{v} \rvert = \sqrt{v_x^2 + v_y^2}$ is Pythagoras again. In physics, $E^2 = (pc)^2 + (mc^2)^2$ (Einstein's energy-momentum relation) has the same structure. In machine learning, the Euclidean distance used to measure similarity between data points is — you guessed it — Pythagoras. One theorem, discovered independently by multiple civilisations, appearing wherever geometry meets algebra.

## Connections

**Prerequisites:**
- [[Powers and Roots (Vocab)]] — squares and square roots; "squared" literally means area of a square

**Leads to:**
- [[Trigonometric Ratios]] — SOH-CAH-TOA requires a right-angled triangle; Pythagoras finds the missing side
- [[Sine and Cosine Rules]] — generalise Pythagoras to non-right-angled triangles; cosine rule reduces to Pythagoras when angle = 90°
- [[3D Trigonometry]] — apply Pythagoras twice to find lengths in 3D
- [[Vectors]] — magnitude $\lvert \mathbf{v} \rvert = \sqrt{v_x^2 + v_y^2}$ is Pythagoras
- [[Surds]] — many Pythagoras answers are irrational ($\sqrt{2}$, $5\sqrt{3}$, etc.)

**Parallel concepts:**
- [[Similarity]] — Euclid's proof (Proof 3) uses similar triangles
- [[Differentiation]] — arc length formula is Pythagoras on infinitesimal triangles
- [[Matrix Transformations]] — distance-preserving transformations (reflections, rotations) preserve Pythagoras

## LaTeX Reference

| Symbol | LaTeX | Notes |
|--------|-------|-------|
| $a^2 + b^2 = c^2$ | `a^2 + b^2 = c^2` | The theorem |
| $\sqrt{a^2 + b^2}$ | `\sqrt{a^2 + b^2}` | Finding the hypotenuse |
| $\sqrt{c^2 - b^2}$ | `\sqrt{c^2 - b^2}` | Finding a shorter side |
| $\sqrt{(x_2-x_1)^2 + (y_2-y_1)^2}$ | `\sqrt{(x_2-x_1)^2 + (y_2-y_1)^2}` | Distance formula |
| $\sqrt{l^2 + w^2 + h^2}$ | `\sqrt{l^2 + w^2 + h^2}` | 3D space diagonal |
