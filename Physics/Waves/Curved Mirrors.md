---
chinese: 曲面镜 (qūmiànjìng)
aliases:
  - 曲面镜
  - 球面镜
  - 凹面镜与凸面镜
  - Concave and Convex Mirrors
  - Spherical Mirrors
prerequisites:
  - "[[Reflection and Refraction]]"
leads_to: []
teach_together:
  - "[[Lenses and Image Formation]]"
  - "[[Ibn al-Haytham and the Question of Seeing]]"
tags:
  - subject/physics
  - domain/waves
  - domain/optics
  - level/AP
  - level/university
  - curriculum/AP-Physics-2
  - syllabus/AP-Physics-2-13-2
  - type/deep
  - type/derivation
  - type/concept
  - notation/mirror-equation
  - misconception/virtual-means-invisible
  - misconception/half-mirror-half-image
  - misconception/concave-always-magnifies
  - misconception/convex-makes-objects-look-closer
  - misconception/spheres-focus-all-rays-perfectly
---

# Curved Mirrors 曲面镜

> *Pick up a shiny metal soup spoon right now. Look into the hollow bowl from arm's length and your face hangs upside down. Pull the spoon slowly towards your eye and the inverted face swells, dissolves into a blur as your eye crosses one magic distance, and suddenly flips upright and giant. Turn the spoon over to its bulging back and your face shrinks right-side up — no matter how close or far you hold it — while nearly the whole room squeezes onto the tiny curve. Nothing in the metal changed. One single rule — angle of incidence equals angle of reflection at every tilted patch of surface — bends light into six different optical machines.*

## Definition

### Formal

A **spherical curved mirror** is a reflecting surface shaped like a cap sliced from a sphere of radius of curvature $R$ and centre of curvature $C$, meeting the **principal axis** at the **vertex** $V$:

- A **concave (converging) mirror** reflects from the *inside* of the sphere ($f > 0$). Paraxial rays parallel to the principal axis reflect to pass through a real **focal point** $F$ in front of the mirror.
- A **convex (diverging) mirror** reflects from the *outside* of the sphere ($f < 0$). Paraxial rays parallel to the principal axis reflect so that they diverge *as if* coming from a virtual focal point $F$ behind the mirror.
- A **plane mirror** ([[Reflection and Refraction]]) is simply the limiting case $R \to \infty$, $f \to \infty$.

In the **paraxial approximation** (rays close to the principal axis), the focal length is half the radius of curvature, and the object distance $u$, image distance $v$, and lateral magnification $m$ obey the **mirror equation**:

$$\boxed{\;f = \frac{R}{2}, \qquad \frac{1}{f} = \frac{1}{u} + \frac{1}{v}, \qquad m = \frac{h_i}{h_o} = -\frac{v}{u}\;}$$

under the **real-is-positive** sign convention (matching [[Lenses and Image Formation]]):
- $u > 0$: real object in front of the mirror.
- $v > 0$: **real image in front of the mirror** (on the reflecting side, where actual rays cross); $v < 0$: **virtual image behind the mirror** (where dashed backward extensions meet).
- $f > 0$ (and $R > 0$): **concave** (converging) mirror; $f < 0$ (and $R < 0$): **convex** (diverging) mirror.
- $m > 0$: **upright** image; $m < 0$: **inverted** image; $|m| > 1$ enlarged, $|m| < 1$ diminished.

### Intuitive

Think of a curved mirror as a seamless mosaic of thousands of tiny flat mirrors glued onto a bowl. Each tiny flat patch still obeys $i = r_{\rm refl}$ locally, using its own surface normal pointing along a radius through the centre $C$. Tilt those tiny mirrors inward (**concave**) and parallel rays are steered inward to cross at one focus; tilt them outward (**convex**) and parallel rays fan outward as though fleeing a point behind the glass.

### 中文锚点

拿一把光亮的金属汤勺，伸直手臂，对着凹进去的勺窝看：你会看到一张倒过来的脸。把勺子慢慢往眼前凑，倒立的脸越变越大，凑到某个位置，整张脸会一下子糊成一片（那就是焦点）；再往前一点点，画面突然翻正，变成一张又大又正的脸！再把勺子翻过去，照凸出来的勺背：不管拿远还是凑近，你的脸始终是正立、缩小的，却能把身后大半个房间都收进这小小的弧面里。说到底，背后起作用的就是同一条反射定律——光打在弧面上的不同位置时，每一处的倾斜方向（也就是法线方向）都不一样，凹面把光线往里拢（汇聚），凸面把光线往外撒（发散）；牙医检查牙齿用的小凹面镜、路口转角的广角镜，再到天文台的巨型反射望远镜，玩的都是这把勺子正反两面的把戏。

![[curved-mirrors-spoon-comic.webp|740]]

---

## Key Vocabulary & Lenses-vs-Mirrors Sign Bridge

| English | 中文 | Meaning / AP notation equivalent |
|---|---|---|
| concave (converging) mirror | 凹面镜（汇聚镜） | reflecting inner surface; $f = +R/2 > 0$ |
| convex (diverging) mirror | 凸面镜（发散镜） | reflecting outer surface; $f = -|R|/2 < 0$ |
| vertex (pole) $V$ | 顶点（光极） | where the principal axis meets the mirror surface |
| centre of curvature $C$ | 曲率中心 | centre of the sphere; every radius $CP$ is a local **normal** |
| focal point $F$ / focal length $f$ | 焦点 / 焦距 | paraxial focus of parallel rays ($f = R/2$) |
| object / image distance $u, v$ | 物距 / 像距 | AP Physics 2 writes $s_o, s_i$; same equation $\frac{1}{s_o}+\frac{1}{s_i}=\frac{1}{f}$ |
| spherical aberration | 球面像差 | marginal rays on a sphere focus *closer* to $V$ than $R/2$, blurring the image |
| parabolic mirror | 抛物面镜 | $y^2 = 4fx$; reflects *every* parallel ray to exact focus $F$ with zero aberration |

> [!warning] The ONE physical difference between Mirror signs and Lens signs
> The algebra $\frac{1}{f} = \frac{1}{u} + \frac{1}{v}$ and $m = -\frac{v}{u}$ is **identical** to [[Lenses and Image Formation]], and **real is still positive ($v > 0$), virtual is still negative ($v < 0$)**. The only geometric flip is *which side of the glass is real*: a lens transmits light to the **far side** (so real images form behind a lens), whereas a mirror reflects light back to the **front side** (so real images form **in front** of a mirror, and virtual images sit **behind** it).

---

## 1. Why $f = R/2$ — and Where a Sphere Fails (Spherical Aberration)

Take a concave spherical mirror of radius $R$ and centre $C$. Send an incoming ray parallel to the principal axis, hitting the mirror at point $P$ at an angle of incidence $\theta$ to the local normal $CP$ (every radius of a sphere is perpendicular to its surface!):

1. **Alternate interior angles:** Because the incoming ray is parallel to the axis $CV$, $\angle PCV = \theta$.
2. **Law of reflection:** $\angle CPF = \theta$, where $F$ is where the reflected ray crosses the axis.
3. **Isosceles triangle $\triangle CFP$:** Two angles equal $\theta$, so sides $CF = FP$. Drop a perpendicular from $F$ to the midpoint $M$ of radius $CP$ (length $R/2$):
   $$\cos\theta = \frac{R/2}{CF} \implies CF = \frac{R}{2\cos\theta}.$$
4. **Distance from vertex $V$ to crossing point $F$:**
   $$\boxed{\;VF = R - CF = R\!\left(1 - \frac{1}{2\cos\theta}\right).\;}$$

Look at what that single exact formula reveals!
- **Paraxial limit ($\theta \ll 1 \implies \cos\theta \approx 1$):** $VF \to R(1 - \tfrac{1}{2}) = \mathbf{R/2}$. That is where $f = R/2$ comes from!
- **Wide marginal rays ($\theta$ not small):** $\cos\theta < 1$, so $CF > R/2$ and **$VF < R/2$** — rays hitting the outer rim of a spherical mirror cross the axis **closer to the mirror** than central rays! Checked numerically in [`curved-mirrors-lab.py`](curved-mirrors-lab.py) for $R = 20\text{ cm}$ ($f = 10.00\text{ cm}$): a ray at $y = 1\text{ cm}$ crosses at $9.99\text{ cm}$, while a marginal ray at $y = 12\text{ cm}$ crosses at **$7.50\text{ cm}$** — missing the focus by **$2.5\text{ cm}$**! That blur is **spherical aberration** (the bright heart-shaped *caustic* you see on the surface of coffee in a mug under a lamp!).
- **The exact cure — a parabola:** If instead the mirror profile follows $x = \frac{y^2}{4f}$, the optical path length from a plane wavefront to $(f,0)$ is constant across every height $y$, so **every parallel ray — central or marginal — reflects to the exact single point $F$**! That is why astronomical reflectors, radio telescopes, and satellite dishes are ground into paraboloids rather than spheres.

![[curved-mirrors-sphere-vs-parabola.svg|800]]

---

## 2. Three Principal Rays & Deriving the Mirror Equation

Just as in [[Lenses and Image Formation]], **every** point on the object sends rays to **every** point on the mirror (covering half the mirror makes the image dimmer, *not* half-missing!). To locate an image cleanly by hand, pick any two of these three principal rays (and use the third as a check):

| Principal ray (from object tip) | Concave mirror ($f > 0$) | Convex mirror ($f < 0$) |
|---|---|---|
| **1. Parallel ray** (red) | Reflects **through $F$** | Reflects **as if from $F$** behind mirror |
| **2. Vertex ray** (purple) | Hits $V$ and reflects at **equal angle** ($\theta_i = \theta_r$) across the axis | Hits $V$ and reflects at **equal angle** across the axis |
| **3. Focal ray** (amber) | Passes through $F$ (or along line from $F$) → reflects **parallel** | Aimed towards $C$ (normal incidence) → reflects **straight back** (or aimed towards $F$ → reflects parallel) |

![[curved-mirrors-ray-diagrams.svg|820]]

### Deriving $\frac{1}{f} = \frac{1}{u} + \frac{1}{v}$ in three lines

Use Panel A above (concave mirror, paraxial vertex plane at $V$, object height $h_o$ at distance $u$, inverted real image height $h_i < 0$ at distance $v$):

1. **Vertex ray (purple) — similar right triangles:** Equal angles at $V$ make the object triangle and image triangle similar:
   $$\frac{-h_i}{h_o} = \frac{v}{u} \implies \boxed{\;m = \frac{h_i}{h_o} = -\frac{v}{u}.\;} $$
2. **Parallel ray (red) — similar triangles through $F$:** The reflected ray drops from height $h_o$ at $V$ through $F$ (distance $f$ away) to height $h_i$ at distance $v$ (so $v - f$ past $F$):
   $$\frac{-h_i}{h_o} = \frac{v - f}{f}.$$
3. **Equate the two expressions for $-h_i/h_o$:**
   $$\frac{v}{u} = \frac{v - f}{f} = \frac{v}{f} - 1.$$
   Divide every term by $v$:
   $$\frac{1}{u} = \frac{1}{f} - \frac{1}{v} \implies \boxed{\;\frac{1}{f} = \frac{1}{u} + \frac{1}{v}.\;}$$

---

## 3. Sweeping Through All Six Regimes

Watch the object glide continuously towards a concave mirror — notice how the real image runs away towards infinity as $u \to f^+$, snaps into parallel rays at $u = f$, and re-emerges behind the mirror as an upright magnified virtual image for $0 < u < f$:

![[curved-mirrors-sweep.mp4]]
*Live exact-geometry ray trace sweeping a concave mirror from $u = 3f$ down to $u = 0.56f$, showing every regime and live $(u, v, m)$ values.*

Rearranging gives $v = \dfrac{fu}{u - f}$ and $m = -\dfrac{f}{u - f}$ (plotted in Panel B of the hyperbola figure above):

| Mirror & object position | Image distance $v$ | Image character | Where you meet it in real life |
|---|---|---|---|
| **Concave, $u \to \infty$** | $v = +f$ | Real, point focus at $F$ | Reflecting telescope primary mirror; solar concentrator |
| **Concave, $u > 2f$** | $f < v < 2f$ | Real, inverted, **diminished** ($-1 < m < 0$) | Looking into a soup spoon at arm's length |
| **Concave, $u = 2f$** | $v = +2f$ | Real, inverted, **same size** ($m = -1$) | Optical bench $1:1$ relay; quick lab check of $R = 2f$ |
| **Concave, $f < u < 2f$** | $v > 2f$ | Real, inverted, **enlarged** ($m < -1$) | Optical projection; moving spoon closer before blur |
| **Concave, $u = f$** | No finite $v$ | Reflected rays leave **parallel** | Car headlights, torches, searchlights (bulb at $F$!) |
| **Concave, $0 < u < f$** | $v < 0$ (behind) | **Virtual, upright, enlarged** ($m > +1$) | Dentist's mirror; shaving / makeup mirror |
| **Convex, any $u > 0$** | $-|f| < v < 0$ | **Virtual, upright, diminished** ($0 < m < +1$) | Car passenger side mirror; shop & blind-corner safety mirrors |

---

## 4. Where Curved Mirrors Are the Working Tool

### 1. Why giant telescopes use mirrors, not lenses

Every modern research telescope — from Newton's 1668 reflector to Hubble, Keck, and the 6.5-metre golden hexagonal mirror of the **James Webb Space Telescope** — is a **reflecting telescope**, not a glass refractor. Three physical reasons decide it:
1. **Zero chromatic aberration:** Glass has a wavelength-dependent refractive index $n(\lambda)$ ([[Reflection and Refraction]]), so a lens focuses blue light closer than red light, ringing stars with rainbow halos. Reflection $i = r_{\rm refl}$ is **completely independent of wavelength** — red, blue, and infrared all focus to the exact same point!
2. **Mechanical support:** A lens must be transparent all the way through, so it can only be held by its rim; above $\sim 1\text{ m}$ diameter, glass sags under its own weight. A mirror reflects from its front coating, so its entire back can be braced with lightweight honeycomb supports and computer-controlled actuators — or built out of 18 aligned hexagonal segments like JWST!
3. **No glass absorption:** Thick lenses absorb ultraviolet and infrared starlight; a front-surface coated mirror reflects infrared cleanly (vital for [[Cosmology]] and [[Exoplanets]]).

### 2. "Objects in mirror are closer than they appear"

Car passenger-side mirrors and blind-corner road mirrors are **convex** ($f < 0$). Because every incoming bundle diverges more strongly on reflection, rays from a much wider swath of the road behind you enter your eye — trading image size for **wide field of view**. Your brain habitually estimates how far away a car is by how big it looks in your eye; because the convex mirror shrinks the car ($0 < m < 1$), your brain misreads the small image as a distant car — even though the virtual image itself actually sits very close behind the mirror ($|v| < |f|$)!

### 3. The dentist's mirror & car headlights

- **Dentist's / makeup mirror:** A concave mirror held closer than its focal length ($0 < u < f$) gives an **upright, magnified virtual image** ($m = \frac{f}{f-u} > 1$) so you inspect a tooth right-side up instead of upside down.
- **Car headlight / parabolic dish:** Reversing the telescope puts a bright LED or filament **at the focal point** ($u = f$) of a parabolic reflector, sending light forward in a tight parallel beam rather than wasting it in all directions.

---

## Worked Examples

*(All numbers verified in [`curved-mirrors-lab.py`](curved-mirrors-lab.py).)*

### Example 1 — Dentist's concave mirror ($0 < u < f$)

A dentist uses a concave spherical mirror of radius of curvature $R = 8.0\text{ cm}$ held $2.5\text{ cm}$ from a tooth. Find the image position, magnification, and nature of the image.

- **Step 1 — Trigger:** Concave spherical mirror with $R$ given. **Tool:** $f = +R/2$:
  $$f = +\frac{8.0}{2} = +4.0\text{ cm}.$$
  Since $u = 2.5\text{ cm} < f = 4.0\text{ cm}$, predict *before calculating*: virtual ($v < 0$), upright ($m > 0$), enlarged ($|m| > 1$).
- **Step 2 — Trigger:** Find $v$ from known $f$ and $u$. **Tool:** Mirror equation $\frac{1}{f} = \frac{1}{u} + \frac{1}{v}$:
  $$\frac{1}{v} = \frac{1}{f} - \frac{1}{u} = \frac{1}{4.0} - \frac{1}{2.5} = 0.25 - 0.40 = -0.15\text{ cm}^{-1} \implies v = \mathbf{-6.67\text{ cm}}.$$
- **Step 3 — Trigger:** Find size and orientation. **Tool:** $m = -v/u$:
  $$m = -\frac{-6.67}{2.5} = \mathbf{+2.67}.$$
- **Conclusion:** A **virtual, upright image**, $2.67\times$ magnified, appearing **$6.67\text{ cm}$ behind the mirror** — matching our prediction!

### Example 2 — Convex passenger-side car mirror ($f < 0$)

A convex side-view mirror has radius of curvature $|R| = 1.60\text{ m}$. A car is $12.0\text{ m}$ behind the mirror. Locate its image and compute its magnification.

- **Step 1 — Trigger:** Convex mirror → negative focal length. **Tool:** $f = -|R|/2 = -0.80\text{ m}$, $u = +12.0\text{ m}$.
- **Step 2 — Trigger:** Solve for $v$. **Tool:** Mirror equation:
  $$\frac{1}{v} = \frac{1}{-0.80} - \frac{1}{12.0} = -1.25 - 0.0833 = -1.333\text{ m}^{-1} \implies v = \mathbf{-0.75\text{ m}}.$$
- **Step 3 — Trigger:** Magnification. **Tool:** $m = -v/u$:
  $$m = -\frac{-0.75}{12.0} = \mathbf{+0.0625} \quad \left(\frac{1}{16}\text{ actual height!}\right).$$
- **Physical sanity check:** $-|f| < v < 0$ ($-0.80 < -0.75 < 0$) and $0 < m < 1$: virtual, upright, strongly diminished, squeezed tightly just behind the mirror surface — which is why a trailing car looks tiny and triggers the warning printed on the glass.

### Example 3 — AP Physics 2 optical bench (concave mirror, real image)

A glowing arrow sits $25.0\text{ cm}$ in front of a concave mirror of focal length $f = +15.0\text{ cm}$. (a) Where must a screen be placed to catch a sharp image? (b) If the arrow is shifted $1.0\text{ cm}$ closer to the mirror, does the screen need to move *towards* or *away from* the mirror, and roughly how far?

- **Step 1 — Trigger:** $f < u < 2f$ ($15 < 25 < 30\text{ cm}$) → real, inverted, enlarged image beyond $2f$. **Tool:** Mirror equation:
  $$\frac{1}{v} = \frac{1}{15.0} - \frac{1}{25.0} = \frac{5 - 3}{75} = \frac{2}{75} \implies v = \mathbf{+37.5\text{ cm}\text{ in front of the mirror}}, \qquad m = -\frac{37.5}{25.0} = \mathbf{-1.50}.$$
- **Step 2 — Trigger:** Small shift $\Delta u = -1.0\text{ cm}$ near fixed $f$. **Tool:** Differentiate $u^{-1} + v^{-1} = f^{-1}$ (identical to [[Lenses and Image Formation]] & [[Connected Rates of Change]]):
  $$\frac{dv}{du} = -\frac{v^2}{u^2} = -m^2 = -(-1.50)^2 = -2.25.$$
  So $\Delta v \approx (-2.25)(-1.0\text{ cm}) = \mathbf{+2.25\text{ cm}}$: the screen must move **away from the mirror** by roughly $2.3\text{ cm}$ (exact check at $u = 24.0\text{ cm}$ gives $v = 40.0\text{ cm}$, $\Delta v = +2.5\text{ cm}$).

---

## Check your understanding

1. A student holds a shiny silver spoon in front of her face and sees an **upright, magnified** eye. Which side of the spoon is she looking into, and where is her eye relative to the focal point $F$?
2. If you tape black cardboard over the **bottom half** of a concave mirror that is projecting a sharp real image of a candle onto a screen, what happens to the image on the screen?
3. Can a **convex** mirror ever form a real image of a real object? Prove your answer in two lines from the mirror equation.
4. Why does a giant astronomical telescope use a **parabolic** mirror rather than either a glass lens or a spherical mirror? Give one physical reason against each.

> [!success]- Check your reasoning
> 1. She is looking into the **concave (hollow) bowl** with her eye **inside the focal length ($0 < u < f$)** — the only mirror geometry that produces an upright, *enlarged* image. (The convex back is always upright and *diminished*.)
> 2. **The entire candle stays intact at the exact same place and size, just half as bright!** Every point of the candle reflects light off the *entire* mirror surface; blocking half the mirror only removes half the rays contributing to every image point.
> 3. **No.** For a convex mirror $f < 0$ and for a real object $u > 0$, so $\frac{1}{v} = \frac{1}{f} - \frac{1}{u}$ is the sum of **two negative numbers**, forcing $v < 0$ (virtual, behind the mirror) for every $u > 0$.
> 4. **Against a glass lens:** dispersion ($n(\lambda)$) causes chromatic aberration, thick glass sags when rim-supported, and glass absorbs IR/UV. **Against a spherical mirror:** wide marginal rays cross short of $R/2$ (**spherical aberration**), whereas a parabola focuses every parallel ray to one sharp point $F$.

---

## Common Misconceptions

### 1. "A concave mirror always magnifies."

Only when $u < 2f$! For any distant object ($u > 2f$), a concave mirror produces a **diminished**, inverted real image — just like looking into a spoon at arm's length.

### 2. "Covering half of a curved mirror cuts off half of the image."

Light from the top of the object hits the top, middle, **and** bottom of the mirror. Covering half the mirror leaves every image point intact — only dimmer.

### 3. "A virtual image cannot be seen or photographed."

Every time you look in a bathroom mirror, a dentist's mirror, or a car side mirror, you are looking directly at a **virtual image**. Virtual only means the reflected rays diverge so a flat paper screen placed at the image location cannot catch them; your eye's lens (or a camera lens) easily focuses those diverging rays onto your retina or sensor.

### 4. "A convex side mirror makes cars look *closer* than they are."

It makes cars look **smaller** ($0 < m < 1$), which tricks your brain into thinking they are **farther away** than they really are — hence the safety warning *"Objects in mirror are closer than they appear"*.

### 5. "Every spherical mirror focuses all parallel rays to one exact point $f = R/2$."

Only **paraxial** rays (close to the axis, $\cos\theta \approx 1$) focus at $R/2$. Wide marginal rays focus closer to the vertex ($VF = R(1 - \frac{1}{2\cos\theta})$), creating spherical aberration; only a **parabolic** mirror focuses all parallel rays to one exact point.

---

## Exam Notes

### AP Physics 2 (§13.2 — Images Formed by Mirrors)

- **Core syllabus home (`AP-Physics-2-13-2`):** Explicitly examines plane, concave (converging), and convex (diverging) spherical mirrors; $f \approx R/2$; real vs virtual images; the three principal rays; mirror equation $\frac{1}{s_i} + \frac{1}{s_o} = \frac{1}{f}$ (here written $\frac{1}{v} + \frac{1}{u} = \frac{1}{f}$); magnification $|M| = \left|\frac{h_i}{h_o}\right| = \left|\frac{s_i}{s_o}\right|$; and experimental linearisation (plotting $\frac{1}{s_i}$ vs $\frac{1}{s_o}$ yields a straight line of slope $-1$ and both intercepts equal to $\frac{1}{f}$!).
- **Boundary statement (2024 CED p. 99):** Limited to plane, concave spherical, and convex spherical mirrors (parabolic mirrors and exact spherical-aberration formulas are conceptual enrichment beyond the AP quantitative boundary).

### Where it is *not* examined

- **Cambridge IGCSE 0625 (`§3.2`):** Examines **plane mirrors** ([[Reflection and Refraction]]) and **thin converging/diverging lenses** ([[Lenses and Image Formation]]), *not* concave or convex curved mirrors.
- **Cambridge A-Level 9702 (2028–30):** Does not examine geometric ray optics (mirrors or lenses).
- **IB Physics (2025 guide):** Theme C.3 covers wave reflection/refraction and diffraction, without a spherical-mirror imaging unit (the legacy 2016 Option C Imaging is retired in the 2025 guide).
- **AP Physics 1 & AP Physics C (Mechanics / E&M):** Geometric optics is not examined (lives exclusively in AP Physics 2 Unit 13).

---

## Connections

- **Direct parent:** [[Reflection and Refraction]] — the local law of reflection $i = r_{\rm refl}$ and plane mirrors as the $R \to \infty$ limit.
- **Optics twin (teach together):** [[Lenses and Image Formation]] — shares the identical algebra $\frac{1}{f} = \frac{1}{u} + \frac{1}{v}$, $m = -\frac{v}{u}$, real-is-positive signs, half-aperture myth, and sensitivity $\frac{dv}{du} = -m^2$, differing only in reflected vs transmitted geometry.
- **Historical & mathematical bridges:** [[Ibn al-Haytham and the Question of Seeing]] — the 11th-century *Book of Optics* investigating spherical and parabolic burning mirrors; [[Quadratic Equations]] — the parabola $y^2 = 4fx$ whose reflective focus property eliminates spherical aberration; [[Connected Rates of Change]] — turning $\frac{dv}{du} = -m^2$ into image velocity; [[Diffraction]] — why giant mirror diameters $D$ improve angular resolution $\theta \approx 1.22\,\lambda/D$ in [[Exoplanets]] and [[Cosmology]].

---

## LaTeX Reference

| Symbol | LaTeX | Notes |
|---|---|---|
| $\dfrac{1}{f} = \dfrac{1}{u} + \dfrac{1}{v}$ | `\dfrac{1}{f} = \dfrac{1}{u} + \dfrac{1}{v}` | Mirror equation (AP writes $s_o, s_i$) |
| $m = \dfrac{h_i}{h_o} = -\dfrac{v}{u}$ | `m = \dfrac{h_i}{h_o} = -\dfrac{v}{u}` | Signed lateral magnification |
| $VF = R\!\left(1 - \dfrac{1}{2\cos\theta}\right)$ | `VF = R\!\left(1 - \dfrac{1}{2\cos\theta}\right)` | Exact spherical axial crossing (aberration) |
| $\dfrac{dv}{du} = -m^2$ | `\dfrac{dv}{du} = -m^2` | Focus sensitivity |
