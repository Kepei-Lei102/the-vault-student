---
chinese: 笛卡尔坐标 (díkǎ'ěr zuòbiāo)
aliases:
  - 笛卡尔坐标
prerequisites:
  - "[[Four Operations (Vocab)]]"
leads_to:
  - "[[Linear Graphs (Vocab)]]"
  - "[[Gradient (Vocab)]]"
  - "[[Equation of a Straight Line (Vocab)]]"
  - "[[Sketching Curves (Vocab)]]"
  - "[[Graphs of Functions]]"
  - "[[Function]]"
  - "[[Vector Geometry]]"
  - "[[Loci (Vocab)]]"
  - "[[Coordinate Geometry of the Circle]]"
  - "[[Length and Midpoint (Vocab)]]"
  - "[[Transformations (Vocab)]]"
  - "[[Travel Graphs (Vocab)]]"
  - "[[Trigonometric Functions]]"
  - "[[Vectors]]"
tags:
  - subject/mathematics
  - domain/algebra
  - domain/geometry
  - level/IGCSE
  - curriculum/OxAQA-9260
  - curriculum/Cambridge-0580
  - syllabus/9260-A10
  - syllabus/0580-E3-1
  - type/vocabulary
  - notation/coordinate-pair
  - misconception/coordinate-order
---

# Cartesian Coordinates 笛卡尔坐标

## Definition

A **Cartesian coordinate system** (笛卡尔坐标系) uses two perpendicular number lines — the **axes** — to specify any point in a plane by a pair of numbers. The horizontal axis is the $x$-axis, the vertical axis is the $y$-axis, and they meet at the **origin** $(0, 0)$.

A point is written as an **ordered pair** $(x, y)$, where $x$ is the **signed horizontal displacement** from the origin and $y$ is the **signed vertical displacement**. With right and up positive, left and down have negative coordinates.

### 中文锚点

朋友在铺着方砖的广场上等你，只说“离喷泉三块砖”，你还是找不到他——喷泉四周都可能。先约好以喷泉为起点，大家面朝同一个方向，再说“向右三块，向前两块”，位置就定下来了。两个数调个顺序，你就会走到别处；第一个数写成负数，就改往左走。坐标能把位置说清楚，靠的正是大家共用同一个起点、方向和报数顺序。

---

## Key Vocabulary

| English | 中文 | Notes |
|---------|------|-------|
| origin | 原点 (yuándiǎn) | The point $(0, 0)$ where the axes meet |
| axis / axes | 坐标轴 (zuòbiāozhóu) | The two perpendicular number lines |
| $x$-axis | $x$ 轴 | The horizontal axis |
| $y$-axis | $y$ 轴 | The vertical axis |
| ordered pair | 有序对 (yǒuxù duì) | $(x, y)$ — order matters: $(3, 5) \neq (5, 3)$ |
| coordinate | 坐标 (zuòbiāo) | Each of the two numbers in the pair |
| $x$-coordinate | 横坐标 (héng zuòbiāo) | The first number; horizontal position |
| $y$-coordinate | 纵坐标 (zòng zuòbiāo) | The second number; vertical position |
| quadrant | 象限 (xiàngxiàn) | One of the four regions the axes divide the plane into |
| plot | 标点 (biāodiǎn) | Mark a point at its coordinates |

---

## The Four Quadrants

The two axes divide the plane into four regions, numbered **anticlockwise** starting from the top right:

| Quadrant | 中文 | Signs of $(x, y)$ | Example |
|----------|------|-------------------|---------|
| I (first) | 第一象限 | $(+, +)$ | $(3, 5)$ |
| II (second) | 第二象限 | $(-, +)$ | $(-4, 2)$ |
| III (third) | 第三象限 | $(-, -)$ | $(-1, -6)$ |
| IV (fourth) | 第四象限 | $(+, -)$ | $(7, -3)$ |

> [!warning] Order matters — $(x, y)$ not $(y, x)$
> The ordered pair is always **$x$ first, then $y$**. $(3, 5)$ is 3 right and 5 up; $(5, 3)$ is 5 right and 3 up. These are different points. The classic memory device: "$x$ before $y$ alphabetically, $x$ before $y$ on the page."

---

## A Fly on the Ceiling — The Story Behind the Name

"Cartesian" comes from **Cartesius**, the Latin form of the name **René Descartes** (1596–1650), the French philosopher and mathematician who introduced this system in his 1637 book *La Géométrie*. (This is the same book where he introduced the $a^n$ notation for powers — see the history note in [[Laws of Indices]].)

Legend has it that Descartes invented the coordinate system while lying sick in bed, watching a fly crawl on the ceiling. He realised he could describe the fly's position at any moment using just **two numbers**: its distance from two perpendicular walls. That moment — whether literally true or not — captures the revolutionary idea: **geometry and algebra are the same thing, viewed from different angles.** A point becomes a pair of numbers; a curve becomes an equation; a circle becomes $x^2 + y^2 = r^2$. Entire fields of mathematics — calculus, linear algebra, modern physics — are built on this bridge.

---

## Exam Notes

### Cambridge 0580 Extended

**Syllabus ref:** E3.1 (Coordinates), and its whole text is one line: "use and interpret Cartesian coordinates in two dimensions." The midpoint and the length of a line segment are **not** part of this row — they have their own, E3.4 (Length and midpoint), tested with the coordinate-geometry cluster rather than as plotting.

**Typical phrasing:** "Plot the point $A(3, -2)$." "Write down the coordinates of $B$."

### OxAQA 9260

**Syllabus ref:** A10 — the same plotting-and-reading vocabulary, feeding the linear-graphs rows that follow it.

### Later study

Coordinate reading remains part of later graph, geometry and calculus problems. Keep the vocabulary (*origin, axes, quadrant, ordered pair*) available even when plotting is only one step of a larger problem.

---

## Beyond the Syllabus

At A-Level and university, Cartesian coordinates generalise in two directions:
- **Higher dimensions** — $(x, y, z)$ in 3D, then $(x_1, x_2, \ldots, x_n)$ in $n$-dimensional space. This powers linear algebra, computer graphics, and machine learning (each data point is a vector in a high-dimensional space).
- **Other coordinate systems** — **polar coordinates** $(r, \theta)$ describe points by distance and angle; **spherical** and **cylindrical** coordinates are used in 3D physics. Each system is best for different symmetries: Cartesian for rectangles, polar for circles.

## Connections

- **Prerequisite:** [[Four Operations (Vocab)]] — basic number handling
- **Leads to:** [[Linear Graphs (Vocab)]] — plotting straight-line equations
- **Leads to:** [[Gradient (Vocab)]] — measuring steepness between two points
- **Leads to:** [[Equation of a Straight Line (Vocab)]] — $y = mx + c$ lives on the coordinate plane
- **Leads to:** [[Sketching Curves (Vocab)\|Sketching Curves]] — quadratics and beyond
- **Leads to:** [[Function]] — $f(x)$ graphs live in the Cartesian plane
- **Parallel:** [[Laws of Indices]] — Descartes introduced both in *La Géométrie* (1637)
