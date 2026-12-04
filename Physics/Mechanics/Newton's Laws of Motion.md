---
chinese: 牛顿运动定律 (Niúdùn yùndòng dìnglǜ)
aliases:
  - 牛顿运动定律
prerequisites:
  - "[[Vectors]]"
  - "[[Vectors in Physics]]"
  - "[[Kinematics Calculus]]"
  - "[[Differentiation]]"
  - "[[Travel Graphs (Vocab)]]"
leads_to:
  - "[[Forces and Equilibrium]]"
  - "[[Friction (Vocab)]]"
  - "[[Linear Momentum]]"
  - "[[Work, Energy and Power]]"
  - "[[Inertia and Bootstrapping]]"
  - "[[Choosing Effective Equations]]"
  - "[[Torque]]"
  - "[[Laws and Theorems]]"
  - "[[The 1919 Eclipse]]"
  - "[[Aristotle to Apollo]]"
tags:
  - subject/physics
  - subject/mathematics
  - domain/mechanics
  - level/A-Level
  - level/IGCSE-extension
  - curriculum/Cambridge-9709
  - curriculum/Cambridge-9702
  - curriculum/Cambridge-0625
  - curriculum/IB-AA
  - curriculum/IB-Physics
  - curriculum/AP-Physics-1
  - curriculum/AP-Physics-C-Mechanics
  - syllabus/9709-4-4
  - syllabus/9702-3-1
  - syllabus/0625-1-3
  - syllabus/0625-1-5
  - syllabus/IB-Physics-A-2-1
  - syllabus/AP-Physics-1-2-1
  - syllabus/AP-Physics-1-2-2
  - syllabus/AP-Physics-1-2-3
  - syllabus/AP-Physics-1-2-4
  - syllabus/AP-Physics-1-2-5
  - syllabus/AP-Physics-1-2-6
  - syllabus/AP-Physics-C-Mech-2-1
  - syllabus/AP-Physics-C-Mech-2-2
  - syllabus/AP-Physics-C-Mech-2-3
  - syllabus/AP-Physics-C-Mech-2-4
  - syllabus/AP-Physics-C-Mech-2-5
  - type/deep
  - type/definition
  - type/theorem
  - type/proof
  - notation/F-equals-ma
  - notation/dp-dt
  - notation/Newton-N
  - notation/dot-derivative
  - misconception/action-reaction-on-same-body
  - misconception/no-force-no-motion
  - misconception/equal-and-opposite-means-equilibrium
  - misconception/inertia-is-mass
---

# Newton's Laws of Motion 牛顿运动定律

## Definition

Newton's three laws of motion are the **operating manual of classical mechanics**. They tell you what motion is, what changes it, and how forces come in pairs. Stated together they take three short sentences:

> [!quote] Newton's Laws of Motion (Principia, 1687)
> **First Law.** A body remains at rest, or in uniform motion in a straight line, unless acted on by a resultant force.
>
> **Second Law.** The resultant force on a body equals the rate of change of its momentum: $\mathbf{F} = \dfrac{d\mathbf{p}}{dt}$. For a body of constant mass, this becomes $\mathbf{F} = m\mathbf{a}$.
>
> **Third Law.** When body A exerts a force on body B, body B exerts an equal-magnitude, opposite-direction force on A. *These two forces act on different bodies.*

Three laws, three different jobs:

- **N1** says what motion looks like *when nothing is pushing*. (It is *not* obvious — humanity got it wrong for two thousand years.)
- **N2** is the *operational definition of force* — force is whatever changes momentum.
- **N3** says forces always come in pairs that act on *different bodies*. The most-misunderstood law.

### 中文锚点

站在平直轨道上匀速行驶的地铁车厢里，哪怕松开扶手也能稳稳站住，因为保持原来的速度本来就不需要合外力；只有列车刹车、提速或拐弯、硬把你的运动状态改变时，你才会猛地晃一下——合力才是“改变运动”的原因，从来不是“维持运动”的原因。同样一脚急刹，质量越大的人越得使劲撑住——质量衡量的正是物体有多抗拒运动状态的改变；而当你伸手往前推扶手杆时，扶手杆也会用同样大小的力往后顶你的手心——这两个力虽然大小相等、方向相反，却永远不会互相抵消，因为它们分别作用在两个物体上：一个推在杆上，另一个顶在你的手上。

## Key Vocabulary

| English | 中文 | Core distinction |
|---|---|---|
| First Law (Law of Inertia) | 牛顿第一定律（惯性定律） | zero resultant force $\iff$ constant velocity (at rest or uniform straight-line motion) |
| Second Law | 牛顿第二定律 | $\mathbf{F}_{\text{net}} = \dfrac{d\mathbf{p}}{dt}$; for constant mass, $\mathbf{F}_{\text{net}} = m\mathbf{a}$ |
| Third Law | 牛顿第三定律 | interaction pair: equal magnitude, opposite direction, **acting on two different bodies** |
| inertia vs mass | 惯性 vs 质量 | inertia is the qualitative property; mass ($m$, in $\text{kg}$) is its quantitative measure |
| mass vs weight | 质量 vs 重量（重力） | mass ($\text{kg}$) is intrinsic; weight $W = mg$ ($\text{N}$) is the gravitational pull at that location |
| free-body diagram (FBD) | 受力分析图（隔离体图） | one isolated body showing only forces acting *on* that body |

---

## Why N1 was Revolutionary — Aristotle vs Galileo vs Newton

![[galileo-pisa-cannonballs.webp]]

*Galileo's apocryphal Tower of Pisa demonstration — two cannonballs of different mass, dropped together, hit the ground simultaneously. The probable myth carries the right physics: with air resistance negligible, mass cancels out of the falling-body equation, and every object accelerates downward at the same $g$. The clean version of this experiment was performed on the Moon by Apollo 15's David Scott in 1971 with a hammer and a feather; the recording is on YouTube.*

For two thousand years before Newton, physics ran on Aristotle's intuition: *to keep something moving, you have to keep pushing it.* If a cart rolls and you stop pushing, the cart stops. Obvious. Aristotle wrote this around 350 BC and it became the consensus view in European universities until the 1600s.

It is also completely wrong.

The reason it *looks* right is that on Earth, friction is everywhere. The cart "needs constant pushing" only because friction keeps subtracting momentum. Remove the friction — say, send the cart out into deep space — and Aristotle's rule fails immediately: the cart coasts forever in a straight line, no push needed.

> [!info] Galileo's thought experiment (c. 1638)
> Galileo imagined a ball rolling down one ramp and up another. With low friction the ball nearly returns to its starting height. Make the second ramp shallower — it rolls farther, still reaching the same height. Make it horizontal — by the same logic, it should keep rolling *forever*, since it has no height to climb back to.
>
> Galileo couldn't quite let go of "circular natural motion" (he thought planets coast in circles, not straight lines). Newton finished the argument: **straight lines, not circles, are the natural state**, and curving requires a force.

![[newton-galileo-ramps.svg|697]]

This is the conceptual leap N1 makes. Bodies don't *want* to stop. They want to keep doing exactly what they're doing — moving in a straight line at constant speed (or sitting still, which is the same thing with $v = 0$). It takes a *force* to deviate. Friction, gravity, tension — all forces — are what make the universe *look* like Aristotle was right when he wasn't.

The technical name for "what bodies want to keep doing" is **inertia** (惯性, guànxìng). N1 is also called the **Law of Inertia** for that reason.

> [!warning] Inertia is not mass — and it's not momentum either
> Three closely-related ideas live in this neighbourhood. They are not the same.
>
> - **Inertia** is the *property* that bodies resist changes to their motion. It's a quality, not a number.
> - **Mass** is the *quantitative measure* of inertia — the bigger $m$ is, the harder it is to change the body's velocity. (This is the operational definition; see N2 below.)
> - **Momentum** $\mathbf{p} = m\mathbf{v}$ is the *current motion bookkeeping* — how much "moving" the body is doing right now.
>
> "A train has more inertia than a tennis ball" really means "a train has more mass." A train at rest still has tons of inertia — but zero momentum. A loose use of "inertia" for "momentum" (as in "the inertia of the markets") is metaphor, not physics.

> [!tip] Beyond physics — N1 in everyday life
> "Bodies want to keep doing exactly what they're doing" describes humans almost as well as it describes blocks on tables. Starting a new habit is hard because nothing is moving yet — you're fighting *static friction*, the version of friction that resists motion *from rest* and that turns out to be larger than the friction once you're moving (the "first day is the hardest" effect). Once you've taken the first step, kinetic-friction physics takes over and the daily activation cost is much smaller. The whole engineering trick of "set up the right environment, then let momentum carry you" is N1 plus a friction model, applied to a brain.
>
> This is its own meta-card territory — see [[Inertia and Bootstrapping]] for the cross-domain treatment that pulls in static vs kinetic friction (physics), activation energy (chemistry), executive function and habit research (psychology), and the cold-start problem (software). N1 is the *physical* statement of why setting up the working environment matters more than willpower.

---

## The Second Law — F = ma is the *Definition* of Force

This is where everything physical happens. N1 set up the picture; N2 quantifies it.

State it three ways, ascending in generality:

$$
\boxed{\;\mathbf{F}_{\text{net}} \;=\; m\mathbf{a} \;=\; m\dfrac{d\mathbf{v}}{dt} \;=\; \dfrac{d\mathbf{p}}{dt}\;}
$$

where $\mathbf{p} = m\mathbf{v}$ is the body's **linear momentum** (动量, dòngliàng) — mass times velocity, the bookkeeping for "how much motion is happening." A separate card, [[Linear Momentum]], gives momentum its full treatment (definition, conservation, collisions); this card uses it as the operational handle that makes the most general form of N2 readable.

The **most general** form is $\mathbf{F} = d\mathbf{p}/dt$. For a body whose mass is constant (most exam scenarios), $\mathbf{p} = m\mathbf{v}$ and $d\mathbf{p}/dt = m \, d\mathbf{v}/dt = m\mathbf{a}$. The constant-mass corollary $\mathbf{F} = m\mathbf{a}$ is the form you'll use most days.

> [!info] Are F = ma and F = dp/dt really the same thing? — a unit-algebra check
> Tracking units through both forms shows they produce the same SI unit (the newton). This is the [[Histograms#Why "Area = Frequency" works — Unit Algebra (Dimensional Analysis 量纲分析)|unit-algebra technique]] used as a sanity check, the same one statistics uses to verify "area under a histogram = frequency."
>
> | Form | Unit algebra | Result |
> |---|---|---|
> | $\mathbf{F} = m\mathbf{a}$ | $\text{kg} \cdot \text{m/s}^2$ | $\text{N}$ |
> | $\mathbf{F} = d\mathbf{p}/dt$ | $\dfrac{\text{kg} \cdot \text{m/s}}{\text{s}} = \text{kg} \cdot \text{m/s}^2$ | $\text{N}$ |
>
> Both produce kg·m/s², which is *defined* to be the newton. The unit-check doesn't *prove* the two forms are equivalent — that needs the product-rule argument (when $m$ is constant, $d(mv)/dt = m \cdot dv/dt$). But it confirms they live in the same dimensional universe, and that's the first thing to verify whenever you suspect a formula is wrong. See [[Physical Quantities and Units]] §"Dimensional homogeneity — the central principle" for the systematic technique.

> [!info] The deeper claim — F = ma is how "force" is *defined*
> Read $\mathbf{F} = m\mathbf{a}$ slowly. There are no instruments measuring "force" on the left and "mass × acceleration" on the right. Force is *defined* by the right-hand side: the force on a body **is** what changes its momentum at the rate $m\mathbf{a}$. If a body is not accelerating, the *resultant* force on it is zero — by definition.
>
> This is what makes Newtonian mechanics a *theory* and not a tautology. The bet Newton placed in 1687 was: *for every observed motion in the universe, there is a force law $\mathbf{F}(\text{position, velocity, time, charges, masses})$ such that $\mathbf{F} = m\mathbf{a}$ predicts the motion correctly.* He spent the rest of *Principia* showing it works for gravity. Subsequent physicists showed it works for tension, friction, springs, electromagnetism (with one upgrade), and most of everyday experience. It eventually breaks for very small things (quantum mechanics) and very fast things (special relativity), but for a block on an incline, it's exact.

### Units forced by F = ma

The SI unit of force is the **newton (N)**. It's defined by $F = ma$ itself:

$$1 \text{ N} \;=\; 1 \text{ kg} \cdot 1 \text{ m/s}^2$$

A force of one newton is "what it takes to accelerate a one-kilogram mass at one metre per second squared." Roughly the weight of a small apple.

### Weight is a force: W = mg

A body of mass $m$ near Earth's surface feels a gravitational force $W = mg$ pointing **downward**. Numerically:

- Cambridge **9709** uses $g = 10$ m/s² for numerical convenience.
- Cambridge **9702** uses $g = 9.81$ m/s² (the data-sheet value).
- Cambridge **0625** uses either, problem-dependent (usually 10).

A 5 kg block has weight $W = 5 \times 10 = 50$ N (9709 convention) or $5 \times 9.81 = 49.05$ N (9702 convention). **Always check the paper** — using the wrong $g$ wastes marks even when the method is right.

> [!info] Mass vs weight — vocabulary trap
> *Mass* (质量) is in kilograms and is the same on Earth, the Moon, and in deep space. *Weight* (重量) is the **force** of gravity in newtons and changes with location: a 60 kg person weighs $\sim 600$ N on Earth and $\sim 100$ N on the Moon. English exam questions are strict about this; Chinese physics is sometimes looser. Do not say "the block weighs 5 kg" in an English exam — write "the block has mass 5 kg" or "the block weighs 50 N."

---

## The Third Law — and the Misconception Slot

Stated formally:

> When body A exerts a force $\mathbf{F}_{AB}$ on body B, body B exerts a force $\mathbf{F}_{BA} = -\mathbf{F}_{AB}$ on A.

The two forces are **equal in magnitude, opposite in direction, and act on different bodies**. The "different bodies" clause is the entire point of N3 and the source of every misunderstanding around it.

### The Misconception — "If forces are equal and opposite, doesn't everything cancel?"

The most common student error: *"You said action equals reaction. So when I push the desk, the desk pushes back equally. They cancel. So no net force. So nothing should move. But my hand still hurts. What gives?"*

The fall-back-on-principle answer: **the two forces in an action-reaction pair act on different bodies, so they cannot cancel each other in any single body's equation of motion.**

Take the example apart:

- Force on the desk: a push from the hand. *This is the only N3 partner relevant to the desk's motion.*
- Force on the hand: a push from the desk (Newton's 3rd law partner of the above). *This is the only N3 partner relevant to the hand's motion.*

The desk doesn't move because *other* forces on the desk (friction with the floor, the desk's own weight, the floor's normal force) cancel the push. The hand hurts because the desk really is pushing back on it.

> [!warning] N3 is not the same as equilibrium
> Equilibrium ($\Sigma \mathbf{F} = \mathbf{0}$) is a statement about *one* body: the *net* force on that body is zero, so its acceleration is zero. The forces in the sum all act on the same object.
>
> N3 is a statement about *two* bodies: when one pushes the other, the other pushes back equally. The two forces never appear in the same body's equation. **They cannot cancel each other.**
>
> If you ever see yourself writing $\mathbf{F}_{AB} + \mathbf{F}_{BA} = \mathbf{0}$ as part of an equilibrium equation for a single body — stop. That's the wrong law.

### Identifying N3 pairs — the "swap-the-nouns" test

Every action-reaction pair has the same form. To check if two forces are an N3 pair, swap the subject and object:

- "Earth pulls the apple down with force $W$" ↔ "Apple pulls Earth up with force $W$." ✅ N3 pair. (Yes, the apple really does pull Earth toward it; Earth's mass is so huge the resulting acceleration is invisible.)
- "Earth pulls the apple down with force $W$" ↔ "The table pushes the apple up with force $N$." ❌ *Not* an N3 pair. Both forces act on the apple. The fact that they're equal in magnitude (because the apple is in equilibrium) is N1, not N3.

The N3 partner of "Earth pulls apple down" is **not** "Table pushes apple up." It's **Apple pulls Earth up** — the partner force never lives in the apple's free-body diagram.

---

## Free-Body Diagrams — the Practice of N's Laws

A **free-body diagram (FBD)** isolates one body and draws every force *on that body*, with no internal stress arrows and no forces *from* that body. It is the engineering tool that makes N1, N2, N3 actually solvable on an exam.

The FBD recipe, four steps:

1. **Pick one body.** Just one. Draw a dot or a small box for it.
2. **Identify every force on that body** — gravity (weight $mg$), normal $N$, friction $f$, tension $T$ in any rope attached, applied push or pull. Skip anything inertial ("centrifugal force" is not a force in N1's frame); skip anything internal.
3. **Draw the arrows.** Start at the body, length roughly proportional to magnitude (for sketches), labelled by symbol.
4. **Resolve into convenient axes** — usually horizontal/vertical, but on an inclined plane use *along the slope* and *perpendicular to the slope*. Apply N2 component-wise: $\Sigma F_x = ma_x$, $\Sigma F_y = ma_y$.

> [!tip] Reading signpost · 阶段停靠路标
> - **IGCSE (`0625` §1.3, §1.5.1):** focus on $W = mg$, 1D collinear resultant forces, N1 in words, and $F = ma$ along a single line (**Example 1** below); inclined planes and multi-body pulley systems belong to AS/A-Level.
> - **AS / A-Level / IB / AP (`9709` P4 §4.4 · `9702` §3.1 · `IB A.2` · `AP-1 / AP-C` Unit 2):** master 2D tilted-axis resolution (**Example 2**) and connected-particle systems (**Examples 3 & 4**), plus $\mathbf{F} = d\mathbf{p}/dt$ for 9702/IB/AP.

> [!tip] 9709 P4 convention
> The 9709 syllabus says: "Vector notation will not be used in the question papers." You'll resolve forces into perpendicular components by hand, never write a boldface $\mathbf{F}$. The FBD is exactly the technique that makes this work — pick axes, decompose every arrow into the chosen axes, write a scalar N2 equation per axis, solve.

For 9702, vector notation can appear; the technique is identical, the typography is different.

![[newton-fbd-incline-block.svg|697]]

*Figure: free-body diagram of a block on a frictionless inclined plane. Three forces — weight $mg$ vertically down, normal $N$ perpendicular to the slope, no friction. Resolved along (downhill) and perpendicular (away from slope) axes, $\Sigma F_\parallel = mg\sin\theta$ gives $a = g\sin\theta$ down the slope; $\Sigma F_\perp = N - mg\cos\theta = 0$ gives $N = mg\cos\theta$. The block accelerates down the slope at a rate that depends only on the angle, not on the mass — Galileo's discovery, derived in two lines.*

---

## Worked Examples — The Four Canonical 9709 P4 Scenarios

These four problem types account for almost every Paper 4 §4.4 question. Master the FBD and the rest is bookkeeping.

### Example 1 — Horizontal motion with friction

![[newton-fbd-horizontal-friction.svg|697]]

A 4 kg block sits on a horizontal surface. A horizontal force of 30 N is applied. The friction between block and surface is 10 N (constant). Find the acceleration. Use $g = 10$ m/s².

*Trigger:* single constant-mass body moving along a horizontal surface under known horizontal forces. *Tool:* isolate the block in an FBD, balance vertical forces ($\Sigma F_y = 0$), and apply scalar N2 ($\Sigma F_x = ma_x$) horizontally.

**FBD on the block** (one body, four forces):

- Weight $W = mg = 40$ N down; normal $N$ up $\implies$ vertical equilibrium gives $N = 40$ N.
- Applied force $30$ N right; friction $10$ N left (opposing motion).

$$\Sigma F_x = ma_x \;\Rightarrow\; 30 - 10 = 4a \;\Rightarrow\; a = \mathbf{5 \text{ m/s}^2 \text{ to the right.}}$$

### Example 2 — Inclined plane (the workhorse)

*(Reuse the schematic FBD from the [[Newton's Laws of Motion#Free-Body Diagrams — the Practice of N's Laws|FBD section]] above — same picture, with $\theta = 30°$ and $m = 5$ kg.)*

A 5 kg block is released from rest on a smooth slope inclined at $30°$ to the horizontal. Find the acceleration down the slope. Use $g = 10$ m/s².

*Trigger:* motion constrained along an inclined plane at angle $\theta$. *Tool:* tilt the coordinate axes parallel and perpendicular to the slope so $N$ has zero parallel component, then apply $\Sigma F_\parallel = ma$.

Resolve weight $mg = 50$ N into slope axes:

- Component **along** (down the slope): $mg \sin 30° = 50 \times 0.5 = 25$ N.
- Component **perpendicular** (into the slope): $mg \cos 30° = 50 \times \tfrac{\sqrt{3}}{2} \approx 43.3$ N (balanced by $N$).

$$\Sigma F_\parallel = ma \;\Rightarrow\; mg\sin\theta = ma \;\Rightarrow\; a = g\sin\theta = \mathbf{5 \text{ m/s}^2 \text{ down the slope.}}$$

Notice: the mass *cancels*. Every block on a smooth slope accelerates at $g\sin\theta$ regardless of mass — Galileo's discovery, falling out of N2 in one step.

### Example 3 — Connected particles over a smooth pulley

![[newton-fbd-pulley.svg|697]]

Two masses, $m_1 = 3$ kg and $m_2 = 2$ kg, are connected by a light inextensible string over a smooth peg. The string is taut. Find the acceleration of the system and the tension. Use $g = 10$ m/s².

*Trigger:* *"light inextensible string"* over a *"smooth peg"* connecting two moving masses. *Tool:* uniform tension $T$ throughout the string and common acceleration magnitude $a$; write N2 separately on each mass along the direction of motion and add the two equations to eliminate internal $T$.

The 3 kg mass falls; the 2 kg mass rises. Take "downward for $m_1$, upward for $m_2$" as positive around the pulley:

- **FBD on $m_1$:** $30 - T = 3a$.
- **FBD on $m_2$:** $T - 20 = 2a$.
- **Add:** $30 - 20 = (3 + 2)a \;\Rightarrow\; a = \mathbf{2 \text{ m/s}^2}$.
- **Back-substitute:** $T = 20 + 2(2) = \mathbf{24 \text{ N}}$.

> [!tip] The "add the equations" trick
> When you add the two N2 equations, the tension cancels — because tension pulls $m_1$ against motion and $m_2$ along motion. What remains is *(net external force along the path) = (total mass) × a*: $(m_1 - m_2)g = (m_1 + m_2)a$. Always isolate a single body afterwards to recover $T$.

### Example 4 — Car towing a trailer

![[newton-fbd-towing.svg|697]]

A car of mass 1200 kg tows a trailer of mass 400 kg via a rigid tow-bar. The car engine produces a forward driving force of 2400 N. Air resistance on the car is 400 N; on the trailer, 200 N. Find the acceleration and the tension in the tow-bar.

*Trigger:* two rigidly coupled bodies moving in 1D, asking first for common acceleration $a$ and then for internal coupling tension $T$. *Tool:* whole-system N2 ($\Sigma F_{\text{ext}} = m_{\text{total}}a$) to find $a$ in one step, then single-body FBD on the trailer (fewer forces) to find $T$.

- **Whole system:** $\Sigma F_{\text{ext}} = 2400 - 400 - 200 = 1800\text{ N}$, $m_{\text{total}} = 1600\text{ kg} \implies a = \dfrac{1800}{1600} = \mathbf{1.125\text{ m/s}^2}$.
- **Isolate trailer:** $T - 200 = 400 \times 1.125 \;\Rightarrow\; T = 200 + 450 = \mathbf{650\text{ N}}$. *(Check on car: $2400 - 400 - 650 = 1350 = 1200 \times 1.125$. ✓)*

---

## Check your understanding

1. A book rests motionless on a horizontal table. Its weight $W$ pulls it down and the table's normal force $N$ pushes it up, with $N = W$. Are $W$ and $N$ a Newton's Third Law pair? If not, name the true N3 partner of each force.
2. A $60\text{ kg}$ passenger stands on bathroom scales inside a lift accelerating **downward** at $1.5\text{ m/s}^2$ (take $g = 10\text{ m/s}^2$). What reading (in newtons) do the scales show?
3. In Example 4, the driver suddenly releases the accelerator (driving force drops to $0$) while the resistive forces remain $400\text{ N}$ on the car and $200\text{ N}$ on the trailer. Find the new deceleration and find whether the tow-bar is now in **tension** or **thrust (compression)** — and its magnitude.

> [!success]- Check your reasoning
> 1. **No — both $W$ and $N$ act on the same body (the book)**, and they vanish independently if you snatch the table away ($W$ remains while $N$ drops to $0$). By the swap-the-nouns test: the N3 partner of *"Earth pulls book down ($W$)"* is *"book pulls Earth up ($W$)"*; the N3 partner of *"table pushes book up ($N$)"* is *"book pushes table down ($N$)"*.
> 2. **$510\text{ N}$.** Scales measure the normal contact force $N$ between passenger and floor. Taking downward positive on the passenger: $mg - N = ma \implies 600 - N = 60(1.5) = 90 \implies N = \mathbf{510\text{ N}}$ (feels lighter while accelerating downward).
> 3. **Deceleration $= 0.375\text{ m/s}^2$, and tension $= 50\text{ N}$ (still pulling forward!).** Whole system (forward positive): $-400 - 200 = 1600a \implies a = -0.375\text{ m/s}^2$. Isolate trailer (assuming forward pull $T$): $T - 200 = 400(-0.375) = -150 \implies T = +50\text{ N} > 0$. Even with engine off, the trailer has proportionally more drag per kg ($200/400 = 0.5\text{ m/s}^2$) than the car ($400/1200 = 0.33\text{ m/s}^2$), so the car still pulls the trailer forward at $50\text{ N}$!

---

## Common Misconceptions

### 1. "No force, no motion" (Aristotle's ghost)

The most stubborn misconception, addressed at length above. *No force* means *no acceleration*, not *no motion*. A puck sliding on ice keeps sliding because the friction is small — N1 is asymptotically right.

### 2. "Action and reaction cancel"

Addressed in the N3 section. They act on different bodies. They **never** cancel.

### 3. "Heavy objects fall faster"

A direct consequence of misreading N2. On a smooth slope or in free fall, $a = g$ (or $g\sin\theta$) — independent of mass, because the gravitational force *and* the inertia both scale with $m$, and they cancel. Galileo's Pisa experiment (probably apocryphal but the physics is real) and the Apollo 15 hammer-and-feather demo on the Moon both verify it.

The reason a feather falls slowly *on Earth* is air resistance. In a vacuum, hammer and feather hit the ground simultaneously.

### 4. "Inertia is mass"

Mass is the **quantitative measure** of inertia (the bigger $m$, the more force needed to produce a given $a$). Inertia itself is the *property* — the tendency to keep doing what you're doing. Don't equate them.

### 5. "Tension differs at the two ends of a rope"

Only when the rope has mass. The standard exam phrase **light inextensible string** means: massless (so tension is the same everywhere along the rope) and unstretchable (so connected particles have the same speed and acceleration magnitude). Both assumptions matter; both are stated for a reason.

---

## Exam Notes

### Cambridge 9709 (AS Level), Paper 4 §4.4

"Apply Newton's laws of motion to the linear motion of a particle of constant mass moving under the action of constant forces, which may include friction, tension in an inextensible string and thrust in a connecting rod" (other resisting forces such as air resistance only "if indicated in the question"); "use the relationship between mass and weight", $W = mg$, with "use of the approximate numerical value 10 (m s⁻²) for $g$ is expected"; motion "vertically or on an inclined plane with constant acceleration", including a rough plane where the acceleration differs up and down; and "the motion of connected particles", e.g. "particles connected by a light inextensible string passing over a smooth pulley, or a car towing a trailer". The four worked examples above are exactly those four bullets. No vector notation; resolve into components.

> [!info] On the 9709 data sheet
> Paper 4 has no formula sheet of its own — every result must come from $F = ma$, $W = mg$, plus the SUVAT formulas and energy formulas covered in the relevant rows.

### Cambridge 9702 (A Level Physics), §3.1 Momentum and Newton's laws of motion

"Understand that mass is the property of an object that resists change in motion"; "recall $F = ma$ and solve problems using it, understanding that acceleration and resultant force are always in the same direction"; "define and use linear momentum as the product of mass and velocity"; "define and use force as rate of change of momentum"; "state and apply each of Newton's laws of motion"; and weight "as the effect of a gravitational field on a mass", equal to $mg$. So $F = \dfrac{dp}{dt}$ is examined directly (variable-mass and impulse questions belong to [[Linear Momentum]]); $g = 9.81$ m s⁻² from the data page.

> [!info] On the 9702 formulae page
> The syllabus's formulae page lists the uniformly accelerated motion equations, kinetic energy and power; it does not print $F = ma$ or $W = mg$, which candidates write from memory.

### Cambridge 0625 (IGCSE Physics), §1.3 and §1.5.1

§1.3: weight as the gravitational force, $W = mg$. §1.5.1 Core: "Know that forces may produce changes in the size and shape of an object"; "Determine the resultant of two or more forces acting along the same straight line"; "Know that an object either remains at rest or continues in a straight line at constant speed unless acted on by a resultant force" (the first law, as a sentence); "State that a resultant force may change the velocity of an object by changing its direction of motion or its speed". Supplement: "Recall and use the equation $F = ma$ and know that the force and the acceleration are in the same direction" and the qualitative circular-motion statements. The third law is not a named row in §1.5.1 as swept; the springs, load–extension graphs and the limit of proportionality in the same section are [[Hooke's Law for Springs]].

### IB Physics, A.2 Forces and momentum (SL and HL)

"Newton's three laws of motion" head the Standard level and higher level list (10 hours), with free-body diagrams, contact forces, friction and momentum in the same theme; no additional HL content changes the laws.

### AP Physics 1 and AP Physics C: Mechanics, Unit 2

Both course descriptions run Topics 2.1 Systems and Center of Mass, 2.2 Forces and Free-Body Diagrams, 2.3 Newton's Third Law, 2.4 Newton's First Law, 2.5 Newton's Second Law, 2.6 Gravitational Force, 2.7 Kinetic and Static Friction, 2.8 Spring Forces and 2.9 Circular Motion (AP 1) or Resistive Forces (AP C). AP 1 is algebraic and diagram-based; AP C adds the differential form and velocity-dependent resistive forces. The conceptual content is identical.

### Where this is *not* examined, and what is unverified

Cambridge 0580, 0606 and 9260 have no mechanics. The IB Mathematics AA guide is not on file, so the tag recording "IB AA" mechanics is not verified; the domestic UK boards named in an earlier version (AQA, OCR, Edexcel) are not on file either and are no longer claimed.

---

## Why Newton's Laws Matter — College and Beyond

These three sentences run a *huge* fraction of physical science:

- **Engineering** — every bridge, building, vehicle, and rocket is designed using N2. Civil engineering is mostly equilibrium ($\Sigma \mathbf{F} = \mathbf{0}$, a special case of N2 with $\mathbf{a} = \mathbf{0}$); mechanical engineering is mostly $\mathbf{F} = m\mathbf{a}$ in motion.
- **Astronomy** — Newton applied N2 plus the inverse-square gravitational force law to derive Kepler's laws of planetary motion. Modern celestial mechanics, satellite orbits, and interplanetary trajectories all use the same equations Newton wrote in 1687, with computer-driven numerical integration in place of his hand calculus.
- **Lagrangian and Hamiltonian mechanics** (university physics) — recast Newton's laws in energy terms. Writing $v = dq/dt$ for generalised velocity, the equations of motion become $\dfrac{d}{dt}\!\left(\dfrac{\partial L}{\partial v}\right) - \dfrac{\partial L}{\partial q} = 0$, completely transforming our view of physics. Same predictions, deeper structure. Quantum mechanics and general relativity both grew out of the Lagrangian picture.
- **Game physics and animation** — every video game, animated film, and physics simulation uses numerical integration of $\mathbf{F} = m\mathbf{a}$ to update positions thirty or sixty times a second. Realistic-feeling motion is exactly what N1 + N2 produces.
- **Relativity (the limit of N2's reign)** — for speeds approaching $c$, $\mathbf{F} = d\mathbf{p}/dt$ remains correct *but* $\mathbf{p} = \gamma m \mathbf{v}$ with $\gamma = 1/\sqrt{1 - v^2/c^2}$. The constant-mass corollary $\mathbf{F} = m\mathbf{a}$ fails. Newton's 2nd law was a *guess* about how momentum changes; turns out it was almost right.

> [!info] Newton² — and the calculus-mechanics handshake
> Newton invented his fluxion notation for first and second time-derivatives ($ds/dt$ and $d^2s/dt^2$, listed in the LaTeX Reference table below) for exactly this purpose: he needed a compact way to write "rate of change of position" because $F = m\,\dfrac{d^2s}{dt^2}$ is the statement of N2 in 1D Cartesian coordinates with constant mass. Newton-the-mathematician invented the calculus; Newton-the-physicist used it the next page over to predict planetary orbits. Two halves of the same brain, one century, one *Principia*. The maths card [[Kinematics Calculus]] tells the calculus side; [[Newton's Laws of Motion]] tells the physics side. Same Newton, same handshake.

---

## Connections

- **Prerequisite:** [[Vectors]] — force, velocity, acceleration, momentum are all vectors; the FBD technique is vector decomposition by another name.
- **Prerequisite:** [[Kinematics Calculus]] — the s/v/a chain is *what* N2 acts on. N2 says: given the force, you get $a$, and integration gives $v$ and $s$.
- **Prerequisite:** [[Differentiation]] — $\mathbf{F} = d\mathbf{p}/dt$ is a derivative.
- **Prerequisite:** [[Travel Graphs (Vocab)]] — pre-calculus version of the same machinery.
- **Component:** [[Forces and Equilibrium|Equilibrium]] — the special case $\mathbf{a} = \mathbf{0}$ of N2; "no acceleration" means "resultant force = 0."
- **Component:** [[The Friction Limit|Friction]] — one of the standard forces appearing in FBDs; limiting friction $F = \mu R$ is what closes 9709 §4.1.
- **Extension:** [[Linear Momentum]] — the integrated form of N2: impulse = change of momentum; conservation of momentum follows from N3 applied to a closed system.
- **Extension:** [[Work, Energy and Power]] — integrating $\mathbf{F} \cdot d\mathbf{s}$ gives the work-energy theorem, derived directly from N2.
- **Extension:** Connected Particles — Examples 3 and 4 generalised; pulleys, multiple masses, slopes.
- **Extension:** Inclined Plane Motion — Example 2 with friction added.
- **Application:** [[Circular Motion]] — for circular motion, $\mathbf{F} = m\mathbf{a}$ with $\mathbf{a}$ pointing toward the centre and magnitude $v^2/r$. (9702 §12.2)
- **Application:** [[Simple Harmonic Motion]] — N2 applied to a restoring force $F = -kx$ gives the SHM equation $\dfrac{d^2x}{dt^2} = -\omega^2 x$.
- **Reverse — historical:** Aristotle's *Physics* (~350 BC) and Galileo's *Dialogue* (1632); the long arc that made N1 possible.
- **Cross-domain bridge:** [[Inertia and Bootstrapping]] — N1 as a model for human productivity, static vs kinetic friction in habit formation, activation energy in chemistry, the cold-start problem in software.

---

## LaTeX Reference

| Symbol | LaTeX | Notes |
|--------|-------|-------|
| $\mathbf{F}$ | `\mathbf{F}` | Force as a vector (9702, A-Level) |
| $F$ | `F` | Magnitude of force / scalar component (9709 P4 convention) |
| $\mathbf{F}_{\text{net}}$ | `\mathbf{F}_{\text{net}}` | Resultant / net force |
| $\Sigma \mathbf{F}$ | `\Sigma \mathbf{F}` | Sum of forces (same as $\mathbf{F}_{\text{net}}$) |
| $\mathbf{p}$ | `\mathbf{p}` | Linear momentum vector |
| $m$ | `m` | Mass (scalar) |
| $\mathbf{a}$ | `\mathbf{a}` | Acceleration vector |
| $\mathbf{F} = m\mathbf{a}$ | `\mathbf{F} = m\mathbf{a}` | Newton's 2nd, constant-mass form |
| $\mathbf{F} = \dfrac{d\mathbf{p}}{dt}$ | `\dfrac{d\mathbf{p}}{dt}` | Newton's 2nd, general form |
| $W = mg$ | `W = mg` | Weight as a force (units N) |
| $N$ | `N` | Normal contact force (also unit "newton" — context disambiguates) |
| $T$ | `T` | Tension in a rope or string |
| $\mathbf{F}_{AB}$ | `\mathbf{F}_{AB}` | Force on B due to A (N3 partner of $\mathbf{F}_{BA}$) |
| $\dot x, \ddot x$ | `\dot x, \ddot x` | Newton's dot notation for $dx/dt, d^2x/dt^2$ |
| $g$ | `g` | Gravitational field strength (10 in 9709, 9.81 in 9702) |
| $\mu$ | `\mu` | Coefficient of friction (limiting friction $F = \mu R$, see [[The Friction Limit]]) |
