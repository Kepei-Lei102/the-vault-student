---
chinese: 功、能与功率 (gōng, néng yǔ gōnglǜ)
aliases:
  - Conservation of Energy
  - Kinetic Energy
  - 功、能与功率
prerequisites:
  - "[[Newton's Laws of Motion]]"
  - "[[SUVAT]]"
  - "[[Vectors]]"
  - "[[Force (Vocab)]]"
  - "[[Area Under a Graph (Vocab)]]"
leads_to:
  - "[[Electric Potential]]"
  - "[[Choosing Effective Equations]]"
  - "[[Kinetic Theory and the Ideal Gas]]"
  - "[[Internal Energy]]"
  - "[[First Law of Thermodynamics]]"
  - "[[Angular Momentum]]"
  - "[[Braking Systems]]"
  - "[[Hooke's Law for Springs]]"
  - "[[Moment of Inertia]]"
  - "[[Simple Harmonic Motion]]"
  - "[[Stress, Strain and Young Modulus]]"
  - "[[The Friction Limit]]"
  - "[[Circular Motion]]"
  - "[[Gravitational Fields]]"
  - "[[Projectile Motion]]"
  - "[[Elastic Strings and Springs]]"
  - "[[Linear Motion under a Variable Force]]"
  - "[[Wave-Particle Duality]]"
  - "[[The Solar System]]"
  - "[[The Kinetic Chain]]"
  - "[[Tendons as Springs]]"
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
  - syllabus/9709-4-5
  - syllabus/9702-5-1
  - syllabus/9702-5-2
  - syllabus/0625-1-7
  - syllabus/IB-Physics-A-3-1
  - syllabus/AP-Physics-1-3-1
  - syllabus/AP-Physics-1-3-2
  - syllabus/AP-Physics-1-3-3
  - syllabus/AP-Physics-1-3-4
  - syllabus/AP-Physics-C-Mech-3-1
  - syllabus/AP-Physics-C-Mech-3-2
  - syllabus/AP-Physics-C-Mech-3-3
  - syllabus/AP-Physics-C-Mech-3-4
  - syllabus/AP-Physics-C-Mech-3-5
  - type/deep
  - type/definition
  - type/theorem
  - type/proof
  - notation/work-W
  - notation/joule-J
  - notation/power-P
  - notation/watt-W
  - misconception/work-includes-perpendicular-force
  - misconception/GPE-needs-absolute-height
  - misconception/conservation-fails-with-friction
  - misconception/power-equals-force-times-velocity-always
---

# Work, Energy and Power 功、能与功率

## Definition

Three connected quantities, with one master theorem tying them together:

| Quantity | English | 中文 | Symbol | Unit | Definition |
|---|---|---|---|---|---|
| Work | work done by a force | 功 (gōng) | $W$ | joule (J) | $W = F s \cos\theta$ |
| Energy | the capacity to do work | 能 / 能量 (néng / néngliàng) | $E$ | joule (J) | "stored work"; comes in many forms |
| Power | rate of doing work | 功率 (gōnglǜ) | $P$ | watt (W) | $P = \dfrac{dW}{dt}$ |

The **master theorem** is the **work–energy theorem**: the *resultant* work done on a body equals the change in its kinetic energy. Almost every "use an energy method" problem in M1 / 9702 / IB / AP comes back to this.

> [!warning] $W$ is overloaded — work AND watt
> The symbol $W$ means **work** (the quantity, in joules) when it appears in equations, and the **watt** (the *unit* of power, in $\text{J/s}$) when it appears as a unit. Cambridge writes "100 W" for "100 watts" and "100 J of work done" for "100 joules of work." The two are not interchangeable; pay attention to context.

### 中文锚点

拎着沉重的行李箱在平坦的机场走廊里匀速直行，手臂固然酸胀，箱子到头来却既没变快也没升高——因为手向上的提力与箱子向前移动的方向垂直，没有半点机械能真正传进箱子里。换成顺着行李车滚动的方向推它，每推一米都在往车里注入能量，这就是**做功**；注入的能量要么变成车速，要么在斜坡上攒成高度。而**功率**衡量的只是做完同一份功的快慢——就像慢悠悠走上一段楼梯，和一口气冲上同一段楼梯，把身体抬高的总功分毫不差，喘得厉害不厉害，差别全在功率。

### Key Vocabulary · 术语对照

| English | 中文 | Unit |
|---|---|---|
| Work | 功 (gōng) | joule, 焦耳 (**J**) |
| Energy | 能量 (néngliàng) | joule (**J**) |
| Kinetic energy | 动能 (dòngnéng) | **J** |
| Gravitational potential energy | 重力势能 (zhònglì shìnéng) | **J** |
| Power | 功率 (gōnglǜ) | watt, 瓦特 (**W**) |
| Work–energy theorem | 动能定理 (dòngnéng dìnglǐ) | — |
| Conservation of energy | 能量守恒 (néngliàng shǒuhéng) | — |
| Efficiency | 效率 (xiàolǜ) | dimensionless |

> [!tip] Reading signpost · 阶段停靠路标
> - **IGCSE Physics (`0625` §1.7):** Focus on energy stores/transfers, $W = Fd = \Delta E$, $\text{KE} = \tfrac{1}{2}mv^2$, $\Delta\text{GPE} = mg\Delta h$, $P = W/t$, and **Efficiency** (`0625` does **not** examine $P = Fv$ or oblique $Fs\cos\theta$).
> - **AS / A-Level, IB & AP (`9709` P4 §4.5, `9702` §5.1–5.2, `IB` A.3, `AP Physics 1 / C` Unit 3):** Master $W = Fs\cos\theta$, the **KE and $P = Fv$ derivations**, the **Work–Energy Theorem** ($W_{\text{net}} = \Delta\text{KE}$), and **Worked Examples 1–4** (`AP Physics C` adds the variable-force integral $W = \int \mathbf{F}\cdot d\mathbf{r}$ and $F = -dU/dx$).

---

## Work — when does a force *do* work?

A force $\mathbf{F}$ acting on a body that undergoes displacement $\mathbf{s}$ does work:

$$\boxed{\;W \;=\; \mathbf{F} \cdot \mathbf{s} \;=\; F s \cos\theta\;}$$

where $\theta$ is the angle between the force and the displacement.

![[work-cosine-projection.svg]]

The factor $\cos\theta$ is the heart of the formula. It says: **only the component of force along the direction of motion does work.** A force perpendicular to motion does *zero* work, no matter how strong it is.

> [!info] Three signs of $\cos\theta$ — three kinds of work
>
> | Angle | $\cos\theta$ | Work | Example |
> |---|---|---|---|
> | $0°$ — force parallel to motion | $+1$ | maximum positive | engine driving a car forward |
> | $90°$ — force perpendicular to motion | $0$ | **zero** | normal force on a block sliding horizontally; gravity on a ball moving sideways; centripetal force on circular motion |
> | $180°$ — force opposite to motion | $-1$ | maximum negative | friction on a sliding block; air resistance on a falling object |
>
> Negative work doesn't mean "no work" — it means *energy is being removed* from the body. Friction does negative work, which is why it slows things down.

Two key consequences students often miss:

1. **A normal force does zero work** on a body sliding along a surface (whether horizontal or inclined) — because the normal is perpendicular to the motion. Even though $N$ is often the largest force in the problem.
2. **Gravity does work only on the *vertical* component of motion.** A ball thrown horizontally falls under gravity and *gravity's* work depends only on how far it falls, not on the horizontal distance. Same total work whether it falls straight down or follows a long parabolic arc to the same final height.

### Work as the area under an F-s graph

For a *variable* force along a path, work is the integral:

$$W \;=\; \int_{s_1}^{s_2} F(s) \, ds.$$

This is the **area under the F-s graph** — exactly analogous to $J = \int F \, dt$ being the area under the F-t graph (impulse, see [[Linear Momentum]]). Work is to displacement as impulse is to time.

![[work-Fs-graph-area.svg]]

---

## Kinetic Energy — derived from the work-energy theorem

A body of mass $m$ moving with speed $v$ has **kinetic energy**:

$$\boxed{\;\text{KE} \;=\; \tfrac{1}{2} m v^2\;}$$

This isn't an arbitrary definition — it falls out of integrating Newton's 2nd law over distance, *defining* KE as "the work needed to bring the body from rest to speed $v$." Let's derive it.

**Setup.** A constant net force $F$ acts on a body of mass $m$, accelerating it from rest to speed $v$ over distance $s$. By N2, $F = ma$. By SUVAT formula 4 with $u = 0$: $v^2 = 2as$, so $as = \tfrac{1}{2} v^2$.

The work done is $W = Fs = (ma)s = m \cdot (as) = m \cdot \tfrac{1}{2} v^2 = \tfrac{1}{2}mv^2$.

So *the work needed to accelerate a body from rest to speed $v$ is $\tfrac{1}{2}mv^2$* — that's what "kinetic energy" *means*.

This argument generalises: even with variable force, integrating $F = ma$ over distance gives the same result via the chain rule (you can see this as a quick exercise — write $F\, ds = ma \, ds = m \dfrac{dv}{dt} \cdot v \, dt = mv \, dv$ and integrate). Energy is a *theorem*, not just a definition.

---

## The Work–Energy Theorem

The combined result, stated for a body of constant mass:

> **Work–energy theorem.** The *net* work done on a body by all forces equals the change in its kinetic energy:
>
> $$\boxed{\;W_{\text{net}} \;=\; \Delta KE \;=\; \tfrac{1}{2} m v^2 - \tfrac{1}{2} m u^2\;}$$

This is the workhorse of "energy method" problems. To find a final speed given an initial speed and the work done by all forces, you don't need SUVAT or N2 — just sum the works and equate to the KE change. Often saves an entire equation over the F=ma approach.

The theorem is valid whether forces are constant or variable, whether the path is straight or curved, and whether multiple forces are acting. It's the single most powerful tool in 1D mechanics that doesn't involve resolving forces explicitly.

---

## Gravitational Potential Energy

Lifting a body of mass $m$ from height $0$ to height $h$ in a uniform gravitational field requires you to do positive work *against* gravity. The amount stored — recoverable when the body falls — is the **gravitational potential energy**:

$$\boxed{\;\text{GPE} \;=\; mgh\;}$$

valid near Earth's surface where $g$ is approximately constant. (For motion over astronomical distances, GPE = $-GMm/r$ — see [[Gravitational Fields|Gravitational Potential Energy]] for the general case.)

> [!info] Reference height — only *differences* matter
> What's "h"? Height *above what*? The truth: GPE has no absolute zero — only **changes** in GPE are physically meaningful. You're free to pick any reference level (the floor, sea level, the centre of the Earth, ...) and call it $h = 0$; what matters is the height *difference* between configurations of the body, not the absolute height.
>
> Practical advice: pick the reference level at the *lowest point* the body reaches in the problem. Then all GPE values are positive, and $\Delta\text{GPE} = mgh_{\text{final}} - mgh_{\text{initial}}$ is read off the heights directly.

### Conservation of mechanical energy — the no-friction case

If the only force doing work on a body is gravity (or other conservative forces — see beyond-syllabus), then **kinetic energy + potential energy is conserved**:

$$\tfrac{1}{2} m v^2 + mgh \;=\; \text{constant}.$$

A body sliding down a frictionless ramp, a roller coaster between hills, a pendulum at the bottom of its swing — all governed by this. The conversion KE ↔ GPE is the most beautiful idea in elementary mechanics: the two reservoirs trade energy back and forth, with the total locked in.

![[energy-roller-coaster.svg]]

*Above: a frictionless roller coaster passing three points. At A (top of the first hill) all energy is GPE. At B (the valley) all of it has been converted to KE. At C (a smaller second hill) the energy is split between GPE and KE — and the dashed green line, total = constant, holds across all three positions. Trade, don't lose.*

---

## Power — the rate of doing work

**Power** is work done per unit time:

$$\text{average power:} \quad \bar P \;=\; \dfrac{W}{t} \qquad\qquad \text{instantaneous power:} \quad P \;=\; \dfrac{dW}{dt}$$

SI unit: the **watt (W)**, defined as $1 \text{ W} = 1 \text{ J/s}$.

For a constant force $F$ acting on a body moving at instantaneous speed $v$ in the direction of the force:

$$\boxed{\;P \;=\; F v\;}$$

This is the workhorse of M1 power problems. Three setups it solves elegantly:

| Setup | Physics | Equation |
|---|---|---|
| Constant speed under driving force + resistance | $a = 0$, so net force = 0 → driving = resistance | $P = F_{\text{driving}} \cdot v$ where $F_{\text{driving}} = R$ |
| "Engine works at constant power", varying speed | $P$ given, $v$ varies → $F$ varies | $F = P/v$, then $F - R = ma$ |
| Maximum / steady speed up a hill | $a = 0$ at steady state → driving = resistance + $mg\sin\alpha$ | $P/v_{\max} = R + mg\sin\alpha$ |

> [!warning] $P = Fv$ requires force ALONG the direction of motion
> The full expression is $P = \mathbf{F} \cdot \mathbf{v} = Fv\cos\theta$. For a force at angle $\theta$ to the velocity, the perpendicular component (which does no work, see above) doesn't contribute to power either. Most M1 problems have force aligned with motion (driving force on a car, gravity on a vertical lift), so $P = Fv$ as a scalar holds. Watch for problems where the angle isn't zero.

---

## Efficiency

Few real-world energy conversions deliver 100% of input as useful output. **Efficiency** measures how much:

$$\boxed{\;\eta \;=\; \dfrac{\text{useful output energy (or power)}}{\text{total input energy (or power)}} \;\times\; 100\%\;}$$

Where does the "missing" energy go? Usually heat (via friction or electrical resistance), sometimes sound, sometimes light. **The total energy is still conserved** — efficiency just tells you what fraction ends up in the form you wanted.

Typical efficiencies: petrol engine ~30%; electric car drivetrain ~80%; bicycle ~95%; LED bulb ~80%; incandescent bulb ~5% (the rest is heat).

> [!info] 0625 §1.7 — energy sources
> The IGCSE 0625 syllabus also requires familiarity with **renewable** vs **non-renewable** energy sources: fossil fuels (coal, oil, gas — non-renewable), nuclear (technically not renewable; very long-lived), solar / wind / hydroelectric / geothermal / biomass / tidal (renewable). At Cambridge IGCSE depth this is mostly vocabulary and qualitative discussion of advantages and disadvantages. Cambridge 9709 and 9702 do not examine energy-resource comparisons; if you are sitting 0625 specifically, treat §1.7.3 as a separate qualitative topic.

---

## When to Use Energy Methods — and when not to

The energy framework is one of several tools in [[Choosing Effective Equations]]. Recognising when to deploy it is the key M1 skill.

**Energy method is the right tool when:**
- The problem gives **distance** and asks for **speed** (or vice versa) without involving time directly.
- The problem mentions **work done** by or against a force.
- The problem says **"use an energy method"** explicitly (Cambridge sometimes does).
- The problem involves **height changes** and asks for speed at different heights.
- A force is **non-constant** but you know the *work* it does (e.g. given as a value or a graph).

**F=ma + SUVAT is better when:**
- The problem involves **time** explicitly.
- The problem asks for **acceleration** (not just speed).
- Forces are **constant** and resolving them into components is straightforward.
- The body has multiple **stages** of motion separated by sharp events (collisions, barriers).

A common Cambridge trick: a question asks two parts, (a) and (b), about the *same* scenario. Part (a) is solved with F=ma; part (b) explicitly says "use an energy method" — *forcing* you to switch frameworks. Students who try to use F=ma + SUVAT for part (b) run out of equations because the problem deliberately makes it harder that way.

---

## Worked Examples — from real M1 papers

### Example 1 — Work done against resistance + Power (J22 P41 Q5)

A car of mass 1200 kg has an engine with a constant driving force of 4500 N. When the car arrives at point P, its speed is 25 m/s. The distance from O to P is $d$ m, and the work done against resistance between O and P is 75 000 J.

(a) Show that $d = 100$ m.
(b) (different scenario, mass-finding via F=ma — skipped here)
(c) Find the steady speed B can maintain at the same engine power, where engine drives 3200 N and resistance is 1200 N.

*Trigger:* Part (a) links initial/final speed ($0 \to 25\text{ m/s}$), distance $d$, and work against resistance with no mention of time; part (c) asks for **steady speed** ($a = 0$) at the same engine power. *Tool:* (a) Work–energy theorem $W_{\text{driving}} - W_{\text{resistance}} = \Delta\text{KE}$; (c) $P = Fv$ paired with $F_{\text{driving}} = R$ at zero acceleration.

**(a) Energy method.** From rest to 25 m/s over distance $d$:

$$W_{\text{net}} = \Delta KE \;\Rightarrow\; W_{\text{driving}} - W_{\text{resistance}} = \tfrac{1}{2}mv^2 - 0$$
$$4500 \cdot d - 75\,000 = \tfrac{1}{2}(1200)(25^2) = 375\,000$$
$$4500 d = 450\,000 \;\Rightarrow\; \boxed{d = 100 \text{ m}}.$$

**(c) Steady speed at same power.** First find the engine's power at P: when the car reaches P, $v = 25$ m/s and the driving force was 4500 N, so
$$P = Fv = 4500 \times 25 = 112\,500 \text{ W} = 112.5 \text{ kW}.$$

At steady speed in scenario B: $a = 0$, so driving force = resistance = 1200 N. Then:
$$P = F_{\text{driving}} \cdot v_{\max} \;\Rightarrow\; 112\,500 = 1200 \cdot v_{\max} \;\Rightarrow\; \boxed{v_{\max} = 93.75 \text{ m/s}}.$$

(That's the steady "top speed" the engine can sustain against the lower resistance — a real Cambridge mark scheme answer.)

### Example 2 — Constant power, two speeds, find acceleration (J23 P43 Q4)

A lorry of mass 15 000 kg has constant engine power and a constant resistance of 6000 N. It passes A and B with speeds 20 m/s and 25 m/s. The acceleration at B is 0.5 times the acceleration at A.

(a) Show the engine power is 200 kW; find the acceleration at $v = 20$ m/s.

*Trigger:* "Constant engine power" combined with an instantaneous **acceleration ratio** at two speeds. *Tool:* Substitute $F_{\text{driving}} = P/v$ into Newton's second law $P/v - R = ma$ at each speed and eliminate $a_A$.

**Setup.** At any speed, $F_{\text{driving}} = P/v$ (since power is constant). N2:

$$\dfrac{P}{v} - R = ma.$$

At $v = 20$: $\dfrac{P}{20} - 6000 = 15\,000 \, a_A$.
At $v = 25$: $\dfrac{P}{25} - 6000 = 15\,000 \, a_B$.

Given $a_B = 0.5 a_A$, eliminate $a_A$:

$$\dfrac{P}{25} - 6000 = 0.5 \left(\dfrac{P}{20} - 6000\right)$$
$$\dfrac{P}{25} - 6000 = \dfrac{P}{40} - 3000$$
$$\dfrac{P}{25} - \dfrac{P}{40} = 3000$$
$$P \left(\dfrac{40 - 25}{1000}\right) = 3000 \;\Rightarrow\; \dfrac{15 P}{1000} = 3000 \;\Rightarrow\; P = 200\,000 \text{ W} = \boxed{200 \text{ kW}}.\;\;\checkmark$$

Then at $v = 20$: $a_A = \dfrac{200\,000/20 - 6000}{15\,000} = \dfrac{10\,000 - 6000}{15\,000} = \boxed{\dfrac{4}{15} \text{ m/s}^2}.$

### Example 3 — "Use an energy method" — slide with friction (J23 P43 Q7)

A child of mass 25 kg slides down a slide. Section XY is curved, section YZ is straight, length 2 m, inclined at angle $\alpha$ where $\sin\alpha = 0.28$. Section YZ tangent to XY at Y. X is 1.8 m above Y. Work done against resistance from X to Y is 50 J. The child comes to rest at Z. (b) Use an energy method to find $\mu$ between child and YZ.

*Trigger:* Explicit prompt **"use an energy method"** across a curved section $XY$ (where normal force varies so SUVAT fails) followed by a rough straight ramp $YZ$ ending at rest. *Tool:* Start-to-finish energy balance $\Delta\text{GPE}_{\text{lost}} = W_{\text{resist},XY} + (\mu mg\cos\alpha)\,d_{YZ}$.

**Setup.** Two sections; energy balance from X to Z.

From X to Y:
$$\text{GPE lost} = mg \cdot (\text{height of X above Y}) = 25 \cdot 10 \cdot 1.8 = 450 \text{ J}.$$
Energy at Y: $\text{KE}_Y = 450 - 50 = 400 \text{ J}$, so $v_Y^2 = 2 \cdot 400 / 25 = 32$, giving $v_Y = \sqrt{32} \approx 5.66$ m/s. (This is part (a).)

From Y to Z, the child decelerates to rest. Energy balance:
$$\text{KE at Y} + \text{GPE lost from Y to Z} = \text{Work done by friction from Y to Z}$$

Heights: Z is below Y by $2\sin\alpha = 0.56$ m. So GPE lost Y→Z = $25 \cdot 10 \cdot 0.56 = 140$ J.
KE at Y = 400 J.
**Total energy available to be dissipated = $400 + 140 = 540$ J.**

Friction force = $\mu N = \mu \cdot mg\cos\alpha = \mu \cdot 25 \cdot 10 \cdot \sqrt{1 - 0.28^2}$. Now $\cos\alpha = \sqrt{1 - 0.0784} = \sqrt{0.9216} = 0.96$.
So friction = $\mu \cdot 25 \cdot 10 \cdot 0.96 = 240\mu$ N.

Work done by friction over 2 m:
$$240 \mu \cdot 2 = 540 \;\Rightarrow\; \mu = \dfrac{540}{480} = \dfrac{9}{8} = \boxed{1.125}.$$

($\mu = 1.125 > 1$ is the exact published mark-scheme value — grippy rubber-on-plastic contact can exceed $\mu = 1$, and balancing start-to-finish energy cuts straight past the curved section $XY$ and the unknown deceleration on $YZ$ in one equation.)

### Example 4 — Constant speed up a slope at constant power (M24 P42 Q3)

A 600 kg crate is pulled up a slope inclined at 30° by a winch at 8 kW (constant power). The crate moves at a constant 2 m/s. Find $\mu$ between crate and slope. Use $g = 10$ m/s².

*Trigger:* Known constant power ($8\text{ kW}$) and **constant speed** ($2\text{ m/s}$, so $a = 0$) up a rough slope. *Tool:* Extract uphill tension from $F = P/v$, then balance forces along and perpendicular to the slope ($F = mg\sin 30° + \mu mg\cos 30°$).

**Constant speed → $a = 0$ → forces balance along the slope.**

Forces along the slope (uphill positive):
- Pull from rope (driving force) $F = P/v = 8000/2 = 4000$ N (uphill).
- Component of weight along slope: $mg\sin 30° = 600 \cdot 10 \cdot 0.5 = 3000$ N (downhill).
- Friction: $\mu N$, opposing motion → downhill.

Normal force perpendicular to slope: $N = mg\cos 30° = 600 \cdot 10 \cdot \sqrt{3}/2 \approx 5196$ N.

Equilibrium along slope:
$$4000 = 3000 + \mu \cdot 5196 \;\Rightarrow\; \mu = \dfrac{1000}{5196} \approx \boxed{0.192}.$$

This is the classic combined-framework problem: $P = Fv$ to extract the driving force, then force balance (constant speed) to solve for $\mu$. Two frameworks in one part. Frameworks can compose.

---

## Common Misconceptions

### 1. "All forces on a moving body do work"

False. *Only the component of force along the direction of motion does work.* The normal force on a sliding block does *zero* work; centripetal force on a body in circular motion does *zero* work; gravity on a body moving sideways does *zero* work *during the sideways portion* (gravity only does work during vertical motion).

### 2. "GPE has an absolute value"

False. Only **changes** in GPE are physically meaningful. Pick any reference level — the answer to any well-posed energy problem is the same.

### 3. "Conservation of energy fails when there's friction"

Energy is *always* conserved (one of the deepest laws in physics). What "fails" is the **conservation of mechanical energy** — KE + PE alone. With friction, mechanical energy is *converted* to heat (and sound, and material deformation), but *total* energy (mechanical + thermal + ...) is still conserved. Cambridge sometimes asks you to compute the "energy lost to friction" as $W_{\text{friction}}$ — that's the energy that left the mechanical reservoir, not energy that disappeared from the universe.

### 4. "$P = Fv$ always"

The full statement is $P = \mathbf{F} \cdot \mathbf{v} = Fv\cos\theta$. For a force perpendicular to velocity (e.g. centripetal), $P = 0$ — the centripetal force does no work, so it transfers no energy. M1 problems usually have force aligned with motion ($\theta = 0$), so the simplified $P = Fv$ holds. Don't apply it blindly to oblique-force scenarios.

### 5. "Work is a vector"

It's not. Work is the *dot product* of two vectors (force and displacement), which yields a scalar. Joules are not directional. Energy and work are scalars throughout.

---

## Check your understanding

1. A satellite of mass $500\text{ kg}$ moves in a circular orbit of radius $r$ at constant speed $7.6\text{ km/s}$ under Earth's gravitational pull $F_g$. How much work does $F_g$ do on the satellite in half an orbit, and why?
   > [!success]- Check your reasoning
   > **Zero joules.** At every instant in a circular orbit, the centripetal gravitational force points radially inward while velocity is tangential ($\theta = 90°$, so $\cos 90° = 0$). Consistently, the satellite's speed — and hence $\text{KE} = \tfrac{1}{2}mv^2$ — does not change ($\Delta\text{KE} = 0 = W_{\text{net}}$).

2. A $2.0\text{ kg}$ block is released from rest at the top of a rough curved track $3.0\text{ m}$ high and leaves the horizontal bottom at $6.0\text{ m/s}$ ($g = 10\text{ m/s}^2$). How much mechanical energy was dissipated against friction?
   > [!success]- Check your reasoning
   > Initial $\text{GPE} = mgh = 2.0 \times 10 \times 3.0 = 60\text{ J}$; final $\text{KE} = \tfrac{1}{2}(2.0)(6.0^2) = 36\text{ J}$. Energy dissipated against friction $= 60 - 36 = \mathbf{24\text{ J}}$ — found without needing the shape of the curve.

3. A car of constant engine power $60\text{ kW}$ climbs a hill against total downward resistance + weight component of $2400\text{ N}$. What is its maximum steady speed up the hill, and why must its driving force decrease as it accelerates toward that speed?
   > [!success]- Check your reasoning
   > Since $P = F_{\text{driving}} v$ is fixed at $60\,000\text{ W}$, as speed $v$ rises the driving force $F_{\text{driving}} = P/v$ falls inversely with $v$. Acceleration stops when $F_{\text{driving}}$ drops to match the $2400\text{ N}$ opposing force: $v_{\max} = 60\,000 / 2400 = \mathbf{25\text{ m/s}}$.

---

## Exam Notes

### Cambridge 9709 (AS Level), Paper 4 §4.5

"Understand the concept of the work done by a force, and calculate the work done by a constant force when its point of application undergoes a displacement not necessarily parallel to the force", $W = Fd\cos\theta$, with "Use of the scalar product is not required"; gravitational potential and kinetic energy "and use appropriate formulae"; "the relationship between the change in energy of a system and the work done by the external forces, and use in appropriate cases the principle of conservation of energy", "Including cases where the motion may not be linear (e.g. a child on a smooth curved 'slide')"; and power "as the rate at which a force does work", including average power and $P = Fv$ for a vehicle whose engine works at a constant rate.

**Common phrasings:** "work done against resistance"; "use an energy method"; "engine works at constant rate" ($P$ constant, so $F$ varies with $v$); "steady speed" ($a = 0$, driving force equals resistance). Paper 4 has no formula sheet.

### Cambridge 9702 (A Level Physics), §5.1 and §5.2

§5.1: "understand the concept of work, and recall and use work done = force × displacement in the direction of the force"; "recall and apply the principle of conservation of energy"; efficiency "as the ratio of useful energy output from the system to the total energy input", and problems with it; "define power as work done per unit time"; "solve problems using $P = W/t$"; "derive $P = Fv$ and use it to solve problems". §5.2: "derive, using $W = Fs$, the formula $\Delta E_p = mg\Delta h$", "recall and use" it; "derive, using the equations of motion, the formula for kinetic energy $E_K = \tfrac12 mv^2$", "recall and use" it. Both derivations above are examinable. The formulae page lists kinetic energy and power.

### Cambridge 0625 (IGCSE Physics), §1.7

§1.7.1 Core: energy "stored as kinetic, gravitational potential, chemical, elastic (strain), nuclear, electrostatic and internal (thermal)"; transfers between stores "by forces (mechanical work done), electrical currents (electrical work done), heating, and by electromagnetic, sound and other waves"; conservation of energy with simple flow diagrams. Supplement: "$E_k = \tfrac12 mv^2$", "$\Delta E_p = mg\Delta h$", and conservation "applied to complex examples involving multiple stages, including the interpretation of Sankey diagrams". §1.7.2 Core: "mechanical or electrical work done is equal to the energy transferred", "$W = Fd = \Delta E$". §1.7.4 Core: power "as work done per unit time and also as energy transferred per unit time", $P = W/t$ and $P = \Delta E/t$. Energy resources are §1.7.3. **$P = Fv$ is not on 0625**; the earlier "Extended: $P = Fv$" is corrected.

### IB Physics, A.3 Work, energy and power (SL and HL)

"That work done by a force is equivalent to a transfer of energy"; "that work done by the resultant force on a system is equal to the change in the energy of the system"; "that power developed $P$ is the rate of work done, or the rate of energy transfer", $P = \dfrac{\Delta W}{\Delta t} = Fv$; and efficiency "in terms of energy transfer or power". 8 hours, no additional HL content.

### AP Physics 1 and AP Physics C: Mechanics, Unit 3

Topics 3.1 Translational Kinetic Energy, 3.2 Work, 3.3 Potential Energy, 3.4 Conservation of Energy and 3.5 Power on both; AP C's work is $\int \mathbf{F}\cdot d\mathbf{r}$ and its potential energy is defined through $F = -\dfrac{dU}{dx}$.

### Where this is *not* examined, and what is unverified

Cambridge 0580, 0606 and 9260 have no mechanics. The IB Mathematics AA guide is not on file (its tag is customary, not verified); the domestic UK boards' "M2 variable force" claim from an earlier version is not on file and is withdrawn.

---

## Why Energy Matters — College and Beyond

- **Conservation of energy is the deepest physical law.** Every successor framework in physics — thermodynamics, electromagnetism, quantum mechanics, general relativity — has its own statement of "energy is conserved" (with appropriate generalisations). The first law of thermodynamics is just energy conservation including heat. Schrödinger's equation in quantum mechanics is built around the energy operator (the Hamiltonian).
- **Noether's theorem (1915)** — energy conservation is the consequence of the laws of physics being invariant under *time translation* (the laws don't change between yesterday and tomorrow). This is the same Noether's theorem that gave us momentum conservation from spatial translation in [[Linear Momentum]]; the symmetry-conservation trio is now complete here. Energy ↔ time-translation symmetry; momentum ↔ spatial-translation symmetry; angular momentum ↔ rotational symmetry.
- **Engineering** — every engineered system that moves energy around, transforms it, or harvests it is governed by efficiency. Power plants, electric motors, jet engines, refrigerators, solar panels, brake regeneration — efficiency engineering is half of mechanical / electrical / chemical engineering.
- **Climate and energy policy** — global energy transition is energy accounting at planetary scale. Renewable vs non-renewable is more than a 0625 vocabulary question; it's the central engineering problem of the 21st century. Wind and solar have efficiency profiles ($\eta < 1$), input limitations (intermittent), and infrastructure requirements ($P = $ rate of energy delivery × time, summed over a year, must equal annual demand).
- **Lagrangian and Hamiltonian mechanics** — the entire alternative formulation of classical mechanics is built around the *Lagrangian* $L(q, v) = T - V$ (kinetic energy minus potential energy, with generalised velocity $v = dq/dt$). Newton's $F = ma$ becomes $\dfrac{d}{dt}\!\left(\dfrac{\partial L}{\partial v}\right) = \dfrac{\partial L}{\partial q}$. Same predictions, deeper structure. Quantum mechanics, particle physics, and general relativity are all built on top of the Lagrangian framework.

> [!tip] The conservation-law trio — now complete
>
> | Symmetry | Conserved quantity | Governing statement |
> |---|---|---|
> | Spatial translation | **Linear momentum** | [[Linear Momentum]] |
> | Rotational symmetry | **Angular momentum** | [[Angular Momentum]] |
> | Time translation | **Energy** | $\Delta E_{\text{total}} = 0$ in a time-invariant system |
>
> Three symmetries, three conservation laws, one structural fact (Noether). When you next see "energy is conserved" or "momentum is conserved" in a physics course, remember: the *reason* is symmetry. That's the modern deep-physics view of why these laws are so universally robust — they're not separate facts about nature, they're the same fact viewed through different windows.

---

## Connections

- **Prerequisite:** [[Newton's Laws of Motion]] — KE = ½mv² is derived by integrating N2 over distance. Power $P = Fv$ uses the same N2 with constant velocity.
- **Prerequisite:** [[SUVAT]] — the energy method is sometimes the alternative to SUVAT (and sometimes its faster cousin).
- **Prerequisite:** [[Vectors]] — work as the dot product of force and displacement.
- **Prerequisite:** [[Force (Vocab)]] — the cast of forces that may or may not do work.
- **Prerequisite:** [[Area Under a Graph (Vocab)]] — work as the area under an F-s graph (analogous to impulse as area under F-t).
- **Energy traded round an orbit:** [[The Solar System]] — a comet falling towards the Sun turns gravitational potential energy into kinetic energy and back, sixty-fold in speed for Halley's.
- **Sibling:** [[Linear Momentum]] — momentum is to time as energy is to position; impulse is to F-t as work is to F-s. Read the two alongside each other.
- **Application:** [[Choosing Effective Equations]] — the energy-method framework is a major one in M1 problem-recognition; "use an energy method" is the explicit cue; constant-speed-with-power and ladder/slope-with-known-distances both reach for energy methods.
- **Cross-domain:** **Conservation of Energy** — the master conservation law of physics; one of the three in Noether's trio.
- **Cross-domain:** [[First Law of Thermodynamics|Thermodynamics]] — first law of thermodynamics is energy conservation including heat; entropy and the second law are the *next* deep idea.
- **Cross-domain:** Lagrangian Mechanics — the energy-based reformulation of all of classical mechanics; lives at the university-level end of the bridge.
- **Leads to:** [[Wave-Particle Duality]] — the electronvolt as the work done by one volt on one electron, and the photoelectric energy ledger hf = Φ + ½mv².

---

## LaTeX Reference

| Symbol | LaTeX | Notes |
|---|---|---|
| $W$ | `W` | Work (in equations); also "watt" as a *unit* (in answers) |
| $W = Fs\cos\theta$ | `W = Fs\cos\theta` | Work definition |
| $\text{KE}$ or $E_K$ | `\text{KE}` or `E_K` | Kinetic energy — Cambridge uses both |
| $\text{GPE}$ or $E_P$ | `\text{GPE}` or `E_P` | Gravitational PE — Cambridge uses both |
| $\tfrac{1}{2} m v^2$ | `\tfrac{1}{2} m v^2` | KE formula |
| $mgh$ | `mgh` | GPE formula |
| $W_{\text{net}} = \Delta KE$ | `W_{\text{net}} = \Delta KE` | Work-energy theorem |
| $P$ | `P` | Power (in equations); avoid using $W$ for "watt" inside formulas |
| $P = Fv$ | `P = Fv` | Power for force along motion |
| $\eta$ | `\eta` | Efficiency (dimensionless) |
| $\mathbf{F} \cdot \mathbf{s}$ | `\mathbf{F} \cdot \mathbf{s}` | Vector dot product form |
