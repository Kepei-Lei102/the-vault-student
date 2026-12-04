---
chinese: 四边形 (sìbiānxíng)
aliases:
  - 四边形
prerequisites:
  - "[[Angle Properties (Vocab)]]"
  - "[[Angles in Parallel Lines (Vocab)]]"
  - "[[Triangles (Vocab)]]"
  - "[[Geometrical Terms (Vocab)]]"
leads_to:
  - "[[Symmetry (Vocab)]]"
  - "[[Transformations (Vocab)]]"
  - "[[Area Under a Graph (Vocab)]]"
  - "[[Area and Perimeter (Vocab)]]"
tags:
  - subject/mathematics
  - domain/geometry
  - level/IGCSE
  - curriculum/OxAQA-9260
  - curriculum/Cambridge-0580
  - syllabus/9260-G5
  - syllabus/0580-E4-1
  - type/vocabulary
  - misconception/trapezium-vs-trapezoid
---

# Quadrilaterals 四边形

## Definition

A **quadrilateral** (四边形) is a polygon with exactly four sides and four angles. The interior angle sum is always $360°$ (because any quadrilateral splits into two triangles: $2 \times 180° = 360°$).

### 中文锚点

用四根木条首尾铰接成一个闭合的四边框架：不管你怎么推拉让它变形，只要沿任意一条对角线切开，它都恰好分成两个三角形，所以内角和永远锁死在 $2 \times 180° = 360°$。从最普通的**四边形**出发，看对边有几组平行就分出了两条支路：如果**只有一组**对边平行，它是**梯形**（英式英语叫 trapezium，美式叫 trapezoid）；而一旦让**两组**对边都平行，就进入了可以左右推斜的**平行四边形**家族——在此基础上，把四个角扶正成直角就是**长方形**，把四根木条截成等长就是**菱形**；如果既要四角方正又要四边等长，图形就锁定为**正方形**。正因为它是平行四边形家族层层加条件得来的后代，正方形天生继承了平行四边形、长方形和菱形的全部性质。

---

> [!tip] Reading signpost · 阶段停靠路标
> - **Cambridge 0580 (E4.1) & OxAQA 9260 (G5):** learn all six special quadrilaterals (`square`, `rectangle`, `parallelogram`, `rhombus`, `trapezium`, `kite`), their side/angle/diagonal properties, and British `trapezium` terminology.

## Key Vocabulary — The Family Tree

Each shape below is a **special case** of the ones above it. Moving down adds constraints.

| English | 中文 | Defining property |
|---------|------|-------------------|
| quadrilateral | 四边形 | Any 4-sided polygon |
| trapezium (UK) | 梯形 (tīxíng) | Exactly **one** pair of parallel sides |
| parallelogram | 平行四边形 (píngxíng sìbiānxíng) | **Two** pairs of parallel sides |
| rectangle | 长方形 / 矩形 (jǔxíng) | Parallelogram with **four right angles** |
| rhombus | 菱形 (língxíng) | Parallelogram with **four equal sides** |
| square | 正方形 (zhèngfāngxíng) | Rectangle + rhombus: four right angles AND four equal sides |
| kite | 风筝形 / 鹞形 (yàoxíng) | **Two** pairs of adjacent equal sides (not opposite) |

> [!warning] Trapezium vs trapezoid — a transatlantic trap
> In **British English** (used by Cambridge and OxAQA): **trapezium** = one pair of parallel sides. In **American English**: **trapezoid** = one pair of parallel sides, and "trapezium" means no parallel sides at all. The meanings are **swapped**. For 9260/0580, always use the British definition.

### Properties at a glance

| Shape | Parallel sides | Equal sides | Diagonals | Angles |
|-------|---------------|-------------|-----------|--------|
| Parallelogram | 2 pairs | Opposite pairs equal | Bisect each other | Opposite equal |
| Rectangle | 2 pairs | Opposite pairs equal | Bisect each other, **equal length** | All $90°$ |
| Rhombus | 2 pairs | **All four** equal | Bisect each other **at right angles** | Opposite equal |
| Square | 2 pairs | All four equal | Bisect at right angles, equal length | All $90°$ |
| Kite | 0 | 2 adjacent pairs | One bisects the other **at right angles** | One pair of opposite angles equal |
| Trapezium | 1 pair | Not necessarily | No special rule | Co-interior angles between parallels sum to $180°$ |

> [!tip] WHY the hierarchy matters
> "Every square is a rectangle" but not every rectangle is a square. The hierarchy means that every property of a parallelogram is automatically inherited by rectangles, rhombuses, and squares. If a question says "ABCD is a parallelogram," you immediately know opposite sides are equal, opposite angles are equal, and diagonals bisect each other — even if the diagram looks like a rectangle.

---

## Key Terms

| English | 中文 | Notes |
|---------|------|-------|
| diagonal | 对角线 (duìjiǎoxiàn) | Line segment connecting non-adjacent vertices |
| bisect | 平分 (píngfēn) | Cut exactly in half |
| perpendicular bisector | 垂直平分线 | Cuts in half at $90°$ |
| adjacent | 相邻的 (xiānglín de) | Next to each other (sharing a vertex) |
| opposite | 对面的 (duìmiàn de) | Across from each other |

---

## Worked Examples

### Example 1 — Diagonal test to identify a quadrilateral

A quadrilateral has diagonals of lengths $10~\text{cm}$ and $24~\text{cm}$ that bisect each other at $90°$. Name the quadrilateral most specifically and find its perimeter.

*Trigger:* diagonals bisect each other ($\Rightarrow$ parallelogram) **at right angles** ($\Rightarrow$ rhombus), with unequal diagonal lengths ($\neq$ square).
*Tool:* rhombus diagonal property + Pythagoras on one of the four congruent right-angled triangles (legs $5~\text{cm}$ and $12~\text{cm}$).

Side length $= \sqrt{5^2 + 12^2} = 13~\text{cm}$, so the shape is a **rhombus** with perimeter $4 \times 13 = 52~\text{cm}$.

### Example 2 — Angles in a trapezium

In trapezium $ABCD$, $AB \parallel DC$, $\angle A = 112°$, and $\angle C = 65°$. Find $\angle D$ and $\angle B$.

*Trigger:* one pair of parallel sides $AB \parallel DC$ cut by side $AD$ and side $BC$.
*Tool:* co-interior angles between parallel lines sum to $180°$ ([[Angles in Parallel Lines (Vocab)]]).

$\angle D = 180° - 112° = 68°$, and $\angle B = 180° - 65° = 115°$. (Check total: $112° + 115° + 65° + 68° = 360°$ ✓.)

---

## Common Mistakes

1. **Saying "a square is not a rectangle."** It is — a square is a special rectangle where all sides are also equal. The hierarchy is inclusive.
2. **Confusing kite and rhombus.** A rhombus has opposite sides equal and parallel. A kite has adjacent sides equal and is generally not a parallelogram (unless it's a rhombus).
3. **Using "trapezoid" in a Cambridge exam.** Use "trapezium" — the British convention.

---

## Check your understanding

> [!success]- 1. Which quadrilaterals ALWAYS have diagonals that cross at $90°$? Which ALWAYS have diagonals of equal length?
> - Diagonals cross at $90°$: **square, rhombus, and kite**.
> - Diagonals have equal length: **square and rectangle** (an isosceles trapezium also has equal diagonals, though not a general trapezium). Only a **square** appears on both lists unconditionally.

> [!success]- 2. True or false: "Every rhombus is a parallelogram, and every kite with all four sides equal is a rhombus."
> **Both true.** A rhombus has two pairs of parallel sides, so it sits inside the parallelogram family; and if a kite's two pairs of adjacent equal sides are all equal to one another, all four sides are equal, making it a rhombus.

---

## Exam Notes

### OxAQA 9260 / Cambridge 0580

**Syllabus ref:** G5 (9260: recall the properties and definitions of square, rectangle, parallelogram, trapezium, kite and rhombus) / E4.1 (0580: the vocabulary of special quadrilaterals — the same six), with their line and rotational symmetry examined under E4.5 and 9260 G6. Questions typically: identify a quadrilateral from its properties, use diagonal properties to find missing angles or lengths, or prove a shape is a particular type by establishing its defining properties. The properties table above covers everything tested.

---

## Connections

- **Prerequisite:** [[Angle Properties (Vocab)]] — angle sum in quadrilaterals = $360°$
- **Prerequisite:** [[Angles in Parallel Lines (Vocab)]] — co-interior angles in trapeziums and parallelograms
- **Prerequisite:** [[Triangles (Vocab)]] — quadrilaterals split into two triangles
- **Leads to:** [[Symmetry (Vocab)]] — each quadrilateral type has characteristic line and rotational symmetry
- **Leads to:** [[Transformations (Vocab)]] — reflections, rotations that map shapes onto themselves
- **Parallel:** [[Polygon Angles (Vocab)]] — quadrilateral is the $n = 4$ case
