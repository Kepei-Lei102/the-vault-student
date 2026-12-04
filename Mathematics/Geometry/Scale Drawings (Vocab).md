---
chinese: 比例尺图 (bǐlìchǐ tú)
aliases:
  - 比例尺图
prerequisites:
  - "[[Plans and Elevations]]"
  - "[[Ratio (Vocab)]]"
  - "[[Proportion (Vocab)]]"
  - "[[Similarity]]"
leads_to: []
tags:
  - subject/mathematics
  - domain/geometry
  - level/IGCSE
  - curriculum/Cambridge-0580
  - syllabus/0580-E4-3
  - syllabus/9260-G12
  - type/vocabulary
  - notation/scale-ratio
  - curriculum/OxAQA-9260
---

# Scale Drawings 比例尺图

## Definition

A **scale drawing** is a representation of a real-world object, drawn in a *fixed proportion* to its true size — every distance on the drawing is the same fraction of the corresponding real distance. Maps, blueprints, and engineering drawings are all scale drawings.

The relationship is captured by a **scale**, expressed in three equivalent ways:

1. As a **ratio** with the same units: "$1 : 50{,}000$" means 1 unit on the drawing = 50,000 units in reality.
2. As a **representative fraction**: $\dfrac{1}{50{,}000}$ — the drawing is 50,000 times smaller than reality.
3. As a **statement of correspondence**: "1 cm represents 500 m" or "1 inch = 1 mile" — direct unit-conversion form.

All three express the same scale; choose whichever is convenient for the problem.

### 中文锚点

装修前看户型图，如果把客厅的长缩到原来的百分之一，宽、门洞和过道也必须同步缩到百分之一，房间才不会在纸上走样。比例尺干的就是这件事：图上任何一段长度，都是对应实际长度乘上同一个倍数。写成“1 : 50000”这样不带单位的纯数字比时，两边必须先换成同一种单位——图上 1 厘米对应实地 50000 厘米，也就是 500 米。分母越小，比例尺反而越大：同样一栋楼在纸上占的地方越大，细节也越清楚；而边长一旦缩到原来的百分之一，面积就会顺着长和宽两个方向同时缩小，变成原来的一万分之一。

---

### Key Vocabulary · 术语对照

| 形式 / English | 中文 | 示例 |
|---|---|---|
| Scale drawing | 比例尺图 (bǐlìchǐ tú) | 按固定比例缩放画出的平面图或地图 |
| Scale (ratio form) | 比例尺 $1 : 50{,}000$ | 两边同单位：图上 $1\,\text{cm}$ 对应实际 $50{,}000\,\text{cm} = 500\,\text{m}$ |
| Representative fraction | 代表分数 $\dfrac{1}{50{,}000}$ | 图上长度为实际长度的五万分之一 |
| Statement form | 文字比例 "$1\,\text{cm}$ represents $500\,\text{m}$" | 直接带不同单位的换算口令 |

> [!tip] Reading signpost · 阶段停靠路标
> - **IGCSE (`0580` E4.3 / `9260` G12) core:** master converting between statement form (`1 cm represents 500 m`) and unit-free ratio form (`1 : 50,000`), plus **area scaling by $k^2$**.

## Three Forms — convertible

A geological survey map at scale $1 : 25{,}000$ means:

- **Ratio form:** $1 : 25{,}000$ (the small "1" is on the *map*, the big "25,000" is in *reality*).
- **Fraction:** $\dfrac{1}{25{,}000}$ — the map is one twenty-five-thousandth of reality.
- **Statement form:** "1 cm on the map = 25,000 cm in reality = 250 m."

To convert ratio → statement, just pick a convenient unit for the "1" side and convert the other side. To convert statement → ratio, ensure both sides use the *same* unit, then read off the multiplier.

> [!warning] Both sides of the ratio must use the same unit
> "$1 : 50{,}000$" with no unit on either side implicitly means "1 unit : 50,000 same units." If the drawing is in cm and reality is in cm, we have a clean numeric ratio. But "1 cm : 500 m" is *not* a numeric ratio — convert to common units first (1 cm : 50,000 cm) to get the numeric form $1 : 50{,}000$.

---

## Worked Examples

### Example 1 — using the scale to find a real distance

> A map has scale $1 : 25{,}000$. Two towns are $8$ cm apart on the map. What is the real distance?

Real distance = $8$ cm × $25{,}000$ = $200{,}000$ cm = $2{,}000$ m = $2$ km.

### Example 2 — going the other way

> A house is $15$ m wide. On a plan with scale $1 : 100$, what width should be drawn?

Drawing width = $15$ m ÷ $100$ = $0.15$ m = $15$ cm.

### Example 3 — area scaling

> A field of area $400$ m² appears on a map with scale $1 : 1000$. What is the field's area on the map?

Lengths scale by $\dfrac{1}{1000}$. Areas scale by $\left(\dfrac{1}{1000}\right)^2 = \dfrac{1}{1{,}000{,}000}$.

Map area = $400$ m² ÷ $1{,}000{,}000$ = $0.0004$ m² = $4$ cm². (Cross-check: a $20 \text{ m} \times 20 \text{ m}$ field becomes $2 \text{ cm} \times 2 \text{ cm} = 4$ cm² on the map. ✓)

> [!info] Length scales by $k$, area by $k^2$, volume by $k^3$
> If the scale (length ratio) is $1 : k$, then the *area* ratio is $1 : k^2$ and the *volume* ratio is $1 : k^3$. This is the **square-cube law** in disguise — see [[Similarity]] for the full treatment. The "linear by $k$, area by $k^2$, volume by $k^3$" pattern is universal across geometry: photographs, scale models, biological allometry, all of it.

### Example 4 — comparing two maps

> One map shows the city at $1 : 50{,}000$; another at $1 : 10{,}000$. Which has more detail?

The map with the *smaller denominator* (i.e., $1:10{,}000$) shows things larger and so contains more detail — every real metre takes 10 cm of paper instead of 2. The "$1$ cm represents fewer real units" map is more zoomed in.

This is a common confusion: a $1:1000$ map is *larger-scale* (more detail) than a $1:1{,}000{,}000$ map, even though the number $1{,}000{,}000$ is bigger.

---

## Common Mistakes

1. **Forgetting unit conversion.** "$1$ cm represents $5$ km" must be converted to a unit-consistent ratio: $1$ cm : $500{,}000$ cm = $1 : 500{,}000$.
2. **Multiplying by the wrong direction.** Drawing → real: *multiply* by the scale. Real → drawing: *divide* by the scale.
3. **Forgetting area scales by the square.** A $1:100$ scale model has $\dfrac{1}{10{,}000}$ the surface area of the original (not $\dfrac{1}{100}$).
4. **Forgetting volume scales by the cube.** A $1:100$ scale model has $\dfrac{1}{1{,}000{,}000}$ the volume — and *that's* why a photographed insect can look the size of a dog but its weight scaled to dog-size would be enormous.

## Check your understanding

> [!question]- Checkpoint 1 — Writing a mixed-unit scale in $1 : n$ form
> On a hike map, $4~\text{cm}$ represents $1.2~\text{km}$. Write the map's scale in the form $1 : n$.
>
> **Answer:** Convert both sides to centimetres first: $1.2~\text{km} = 1200~\text{m} = 120{,}000~\text{cm}$. Then $4~\text{cm} : 120{,}000~\text{cm}$ simplifies on dividing by $4$ to **$1 : 30{,}000$**.

> [!question]- Checkpoint 2 — Real lake area from a map measurement
> A lake covers $6.5~\text{cm}^2$ on a $1 : 20{,}000$ map. Find the actual area of the lake in $\text{km}^2$.
>
> **Answer:** $1~\text{cm}$ on the map represents $20{,}000~\text{cm} = 0.2~\text{km}$, so $1~\text{cm}^2$ on the map represents $(0.2~\text{km})^2 = 0.04~\text{km}^2$. Actual lake area $= 6.5 \times 0.04 = \mathbf{0.26~\text{km}^2}$.

---

## Exam Notes

### Cambridge 0580

**Syllabus ref:** E4.3 *Scale drawings*, two points — (1) "draw and interpret scale drawings", with the note that **a ruler must be used for all straight edges**; (2) "use and interpret **three-figure bearings**", measured clockwise from north, 000° to 360°, including the reverse bearing (the syllabus's example: the bearing of A from B when the bearing of B from A is 025°) and the words north, east, south and west ([[Bearings (Vocab)]]). Reading and converting scales is the first point in practice. Standard patterns:

- "On a map with scale $1 : 200{,}000$, the distance between two cities is $7.5$ cm. Find the real distance in km."
- "A bedroom in a flat is $4.5$ m by $3.2$ m. Draw a scale plan using a scale of $1 : 50$." (Drawing: $9 \text{ cm} \times 6.4 \text{ cm}$.)
- "A field has actual area $12{,}000$ m². On a map of scale $1 : 1000$, find the area on the map." ($k = 1000$, $k^2 = 10^6$, area = $0.012$ m² = $120$ cm².)

---

## Connections

- **Prerequisite:** [[Ratio (Vocab)]] — scale is a ratio
- **Prerequisite:** [[Proportion (Vocab)]] — drawings preserve proportional structure
- **Sibling:** [[Similarity]] — the formal "$k$, $k^2$, $k^3$" scaling law for similar shapes
- **Application:** *cartography* — every map is a scale drawing; large-scale vs small-scale terminology
- **Application:** *engineering drawings* — blueprints, exploded diagrams, mechanical CAD
- **Application:** *biology* — Galileo's square-cube law (why elephants are not just scaled-up mice)

---

## LaTeX Reference

| Symbol | LaTeX | Notes |
|---|---|---|
| $1 : 50{,}000$ | `1 : 50{,}000` | scale ratio with thousands separator |
| $\dfrac{1}{50{,}000}$ | `\dfrac{1}{50{,}000}` | representative fraction |
| $k, k^2, k^3$ | `k, k^2, k^3` | length, area, volume scale factors |
