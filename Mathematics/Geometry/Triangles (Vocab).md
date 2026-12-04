---
chinese: 三角形 (sānjiǎoxíng)
aliases:
  - 三角形
prerequisites:
  - "[[Angle Properties (Vocab)]]"
  - "[[Geometrical Terms (Vocab)]]"
leads_to:
  - "[[Pythagoras Theorem]]"
  - "[[Trigonometric Ratios]]"
  - "[[Congruence]]"
  - "[[Similarity]]"
  - "[[Geometrical Proof]]"
  - "[[Geometrical Constructions (Vocab)]]"
  - "[[Area and Perimeter (Vocab)]]"
  - "[[Circle Theorems I]]"
  - "[[Circle Theorems II]]"
  - "[[Quadrilaterals (Vocab)]]"
  - "[[Vectors]]"
tags:
  - subject/mathematics
  - domain/geometry
  - level/IGCSE
  - curriculum/OxAQA-9260
  - curriculum/Cambridge-0580
  - syllabus/9260-G1
  - syllabus/0580-E4-1
  - type/vocabulary
  - misconception/isosceles-base-angles
---

# Triangles 三角形

## Definition

A **triangle** (三角形) is a polygon with exactly three sides and three angles. The angle sum is always $180°$ — this is proven from [[Angles in Parallel Lines (Vocab)]] (draw a line through one vertex parallel to the opposite side).

### 中文锚点

用四根木条钉成一个长方形框，轻轻一推就会歪成平行四边形；可只要把三根木条首尾相接钉成三角形，不用加斜撑也天生稳固——屋顶桁架、自行车车架和塔吊吊臂全都靠它承重。给任意一个三角形归类，可以同时按两个互不干扰的维度给它贴标签：一看**三条边的长短**（三边相等、只有两边相等、三边互不相等），二看**最大那个角张得多开**（比直角小、正好是直角、还是比直角大）——因为三个内角加起来永远是半圈（$180^\circ$），直角或钝角最多只能出现一个。

---

## Key Vocabulary

| English | 中文 | Definition |
|---------|------|------------|
| triangle | 三角形 (sānjiǎoxíng) | Three-sided polygon |
| scalene | 不等边三角形 (bùděngbiān) | All three sides different, all three angles different |
| isosceles | 等腰三角形 (děngyāo) | Two equal sides; the angles opposite them (base angles) are also equal |
| equilateral | 等边三角形 (děngbiān) | All three sides equal; all angles $= 60°$ |
| right-angled | 直角三角形 (zhíjiǎo) | One angle is exactly $90°$ |
| hypotenuse | 斜边 (xiébiān) | The side opposite the right angle — always the longest side |
| base | 底边 (dǐbiān) | Any side chosen as the "bottom" for area calculations |
| height / altitude | 高 (gāo) | Perpendicular distance from the base to the opposite vertex |
| vertex (pl. vertices) | 顶点 (dǐngdiǎn) | A corner of the triangle |
| interior angle | 内角 (nèijiǎo) | Angle inside the triangle; three interior angles sum to $180°$ |
| exterior angle | 外角 (wàijiǎo) | Angle formed by one side and the extension of an adjacent side; equals the sum of the two non-adjacent interior angles |

---

## Classification — Two Independent Systems

Triangles are classified by **sides** and by **angles** independently. A triangle gets one label from each system:

| By sides | By angles |
|----------|-----------|
| Scalene (all different) | Acute (all angles $< 90°$) |
| Isosceles (two equal) | Right (one angle $= 90°$) |
| Equilateral (all equal) | Obtuse (one angle $> 90°$) |

So you can have a "right isosceles triangle" (the 45-45-90) or a "scalene obtuse triangle." The two systems are independent.

> [!tip] Equilateral is a special case of isosceles
> An equilateral triangle has *three* pairs of equal sides, so it satisfies the isosceles definition three times over. Every equilateral triangle is isosceles, but not vice versa.

---

## Key Properties

**Angle sum:** $A + B + C = 180°$ in any triangle. This means a triangle can have **at most one** right or obtuse angle.

**Exterior angle theorem:** An exterior angle of a triangle equals the sum of the two non-adjacent interior angles. This is a direct consequence of the $180°$ sum — see [[Angle Properties (Vocab)]].

**Isosceles base angles:** If two sides are equal, the angles opposite those sides are equal. The converse is also true: if two angles are equal, the sides opposite them are equal.

---

## Worked Examples

### Example 1 — Base angles in an isosceles triangle

In $\triangle ABC$, $AB = AC$ and $\angle BAC = 44°$. Find $\angle ABC$.

*Trigger:* Equal side marks ($AB = AC$) identify an isosceles triangle with apex angle $A$. *Tool:* Angles opposite equal sides are equal ($\angle ABC = \angle ACB$), combined with the $180°$ interior-angle sum.

$$\angle ABC = \dfrac{180° - 44°}{2} = \dfrac{136°}{2} = \mathbf{68°}.$$

### Example 2 — Exterior angle shortcut

Side $BC$ of $\triangle ABC$ is extended to $D$. Given $\angle BAC = 52°$ and exterior angle $\angle ACD = 119°$, find $\angle ABC$ and classify $\triangle ABC$ by its angles.

*Trigger:* One side extended past a vertex forms an exterior angle alongside a known remote interior angle. *Tool:* Exterior angle theorem $\angle ACD = \angle BAC + \angle ABC$.

$$\angle ABC = 119° - 52° = \mathbf{67°}, \qquad \angle ACB = 180° - 119° = 61°.$$

Since all three interior angles ($52°, 67°, 61°$) are strictly less than $90°$ (and all three differ), $\triangle ABC$ is **acute-angled** (and **scalene**).

---

## Common Mistakes

1. **Confusing "isosceles" and "equilateral."** Equilateral means all three equal; isosceles means (at least) two equal. Every equilateral triangle is isosceles, but a triangle with sides 5, 5, 3 is isosceles and not equilateral.
2. **Assuming the "base" is always at the bottom.** Any side can be the base — what matters is that the height is perpendicular to whichever side you choose.
3. **Forgetting that an equilateral triangle has all angles $60°$**, not $90°$.

---

## Check your understanding

1. One angle of an isosceles triangle is $100°$. Explain why there is **only one** possible set of three angles (unlike when one angle is $50°$, which gives two possible sets).
   > [!success]- Check your reasoning
   > Because $A + B + C = 180°$, a triangle cannot have *two* $100°$ angles ($100° + 100° = 200° > 180°$). Thus $100°$ must be the unique apex angle, forcing the two equal base angles to be $(180° - 100°)/2 = \mathbf{40°, 40°}$. By contrast, $50°$ could be either the apex ($50°, 65°, 65°$) or a base angle ($50°, 50°, 80°$).

2. Can you draw an **equilateral right-angled** triangle in the Euclidean plane? Why or why not?
   > [!success]- Check your reasoning
   > **No.** Every equilateral triangle has three equal interior angles of $180° / 3 = 60°$, so none of its angles can equal $90°$.

---

## Exam Notes

### OxAQA 9260 / Cambridge 0580

**Syllabus ref:** G1 (9260: "the names and properties of isosceles, equilateral and scalene triangles, and also right-angled, acute-angled and obtuse-angled triangles") / C4.1 and E4.1 Geometrical terms (0580, Core and Extended alike). Triangle vocabulary is assumed knowledge — it appears as part of larger geometry questions rather than standalone. "Name the type of triangle" questions are rare but do appear at Core level. More commonly, knowing that a triangle is isosceles unlocks the base-angle property needed to find a missing angle.

---

## Connections

- **Prerequisite:** [[Angle Properties (Vocab)]] — angle sum, exterior angles
- **Leads to:** [[Pythagoras Theorem]] — right-angled triangles specifically
- **Leads to:** [[Trigonometric Ratios]] — ratios defined in right-angled triangles
- **Leads to:** [[Congruence]] — SSS, SAS, ASA, RHS conditions
- **Leads to:** [[Similarity]] — AA condition, scaling
- **Parallel:** [[Polygon Angles (Vocab)]] — triangles are the building block; any polygon splits into triangles
