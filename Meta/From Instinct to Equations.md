---
chinese: 从本能到方程 (cóng běnnéng dào fāngchéng) — 数学建模的威力与模糊所指的边界
aliases:
  - 从本能到方程
  - 建模的威力与边界
  - Formalisation and Fuzzy Reference
prerequisites:
  - "[[Set]]"
  - "[[Function]]"
  - "[[Laws and Theorems]]"
leads_to: []
teach_together:
  - "[[When a Model Breaks]]"
  - "[[Change the Representation]]"
  - "[[Compression Is Intelligence]]"
tags:
  - subject/methodology
  - subject/philosophy
  - subject/mathematics
  - domain/modelling
  - domain/cognition
  - domain/problem-solving
  - level/life
  - level/university
  - type/methodology
  - type/cross-domain
  - misconception/everything-can-be-formalised-without-loss
  - misconception/fuzzy-language-is-just-sloppy-math
  - misconception/equations-are-the-territory
---

# From Instinct to Equations 从本能到方程

> *Every equation in physics and every line of code in computer science begins with the same two childhood instincts: **sorting things into baskets** ([[Set]]) and **lining them up in order**. Wire those two together and you get a [[Function]]; lock down what stays unchanged and you get an equation that can land a probe on a comet. Yet here is the twist that a purely mathematical training hides: **our living world still cannot be perfectly reproduced by equations.** At that exact boundary, the **fuzzy reference** of natural language stops being a weakness and becomes one of the sharpest tools human intelligence possesses.*

## The thesis in one breath

Turning reality into mathematics is a **four-step act of sharpening** — replacing blurred, living experience with crisp sets, ordered scales, reproducible functions, and invariant laws. Where reality tolerates sharp fences, formalisation gives us superhuman leverage: exact predictions, zero-drift chains of reasoning, and unification across unrelated domains.

**But sharpening always has a cost: every fence excludes.** Because large parts of the real world — open environments, human relationships, evolving classrooms, ethics, and early scientific discovery — still resist complete mathematical reproduction, forcing them into premature symbols shears away the very context that governs them. In those territories, **natural language's fuzzy reference (模糊所指)** is not "broken math" waiting to be cleaned up — it is a high-bandwidth, adaptive advantage zone that formal systems cannot yet match.

### 中文锚点

想象同一个上午要干的两件截然不同的事。第一件事是验算一座人行天桥能不能安全承载五十个人：这时候对施工方说“梁做得结实点儿”毫无用处，你必须划清边界、把力放到数轴上、写成精确方程，保证推演二十步也不走样。一小时后，同事在你耳边轻声说起一位刚进教室的学生：“今天别逼他太紧，他这两天有点脆。”短短十几个字，没有任何公式规定什么叫“太紧”、什么叫“脆”，可你瞬间就调准了语气、节奏和提问方式，还能在接下来各种意料之外的小插曲里随机应变。这一冷一热，正好划出了数学建模的威力与边界：数学从人类分类、排序、找因果的本能里长出来，凡是能划清边界的世界，它所向披靡；但现实世界至今还远不能被方程完美复现，在那些边界敞开、语境流动的活问题里，自然语言的“模糊所指”非但不是缺陷，反而成了最不可替代的优势所在。

![[from-instinct-to-equations-comic.webp|740]]

---

## Key Vocabulary · 术语对照

| English | 中文 | One-line meaning |
|---|---|---|
| formalisation | 形式化 | translating a messy phenomenon into explicit sets, scales, functions, and rules |
| system boundary | 系统边界 | the sharp fence deciding which variables sit inside a model and which stay outside |
| fuzzy reference | 模糊所指 | words whose referent adapts fluidly to context rather than obeying a binary $x \in S$ test |
| open texture | 开放质地 | legal/philosophical property of concepts (like *"reasonable"*) that stay workable under unforeseen edge cases |
| Frame Problem | 框架问题 | the impossibility of enumerating in advance every background fact that might suddenly become relevant |
| Goodhart's Law | 古德哈特定律 | when a numerical proxy becomes the rigid target, gaming destroys the real quality it stood for |
| incubator loop | 孵化回路 | fuzzy human metaphors exploring a frontier until part of it crystallises into new mathematics |

---

## 1. The Formalisation Ladder — how reality becomes an equation

You do not need a university degree to see where mathematics comes from. Every mathematical model in science and engineering climbs the **exact same four rungs** out of ordinary human perception (the spine introduced in [[Set]] and [[Function]]):

1. **Classify — draw a sharp fence ([[Set]]):** Decide what counts as an object and what stays outside the system. A tumbling steel hammer becomes one body of mass $M$; air molecules, room temperature, and the colour of the paint are thrown outside the fence. Inside a set, membership is binary: either $x \in S$ or $x \notin S$.
2. **Order — put elements onto a scale ([[Ordering and Inequalities Notation (Vocab)]]):** Turn "heavier / lighter" and "earlier / later" into an ordered coordinate axis — metres, seconds, kelvin, bits. Ordering unlocks subtraction (how far?), ratios (how many times?), and limits (what happens as $\Delta t \to 0$?).
3. **Map — wire Domain to Range ([[Function]]):** Declare a reproducible correspondence: give the model a time $t$ (Domain), and it returns a unique position $x(t)$ (Range). The moment Domain becomes physical space or time, **physics grows directly out of functions**.
4. **Lock the invariant — write the equation or algorithm:** Discover what does *not* change as the system evolves (energy, momentum, charge, flux, loop invariant), and compress an infinite table of pairs into one line: $F = ma$, $\frac{1}{u} + \frac{1}{v} = \frac{1}{f}$, or the Friedmann equation in [[Cosmology]].

![[from-instinct-to-equations.svg|840]]

---

## 2. Why the Sharp-Fence Zone Wins — three superpowers of equations

Once a piece of reality survives those four steps without losing what matters, mathematics hands you three powers that ordinary prose can never replicate:

1. **Zero-drift long inference chains:** Play a twenty-step game of "telephone" in natural language and the meaning mutates beyond recognition. Run twenty steps of algebra or a ten-million-instruction compiler, and the logical truth value is preserved to the last bit.
2. **Exact counterfactual prediction:** Words can tell you *"a concave spoon flips your face when it gets close."* The mirror equation $v = \frac{fu}{u-f}$ ([[Curved Mirrors]]) tells you the *exact* centimetre where the flip happens, the exact magnification $+2.67\times$, and what happens if you halve the radius of curvature — before anyone touches a piece of glass.
3. **Structural transfer across unrelated worlds:** Stripping away surface details reveals deep shared skeletons. The exact same differential equation governs a mass on a spring ([[Simple Harmonic Motion]]), charge sloshing in an RLC circuit, and sway in a skyscraper; the exact same polynomial multiplication counts coin combinations and dice sums ([[Generating Functions]]).

---

## 3. The Formalisation Wall — why reality cannot yet be perfectly reproduced

If equations are that powerful, why not turn *everything* into equations — every classroom decision, every medical conversation, every legal standard, every act of parenting or leadership?

Because **our real world is still far richer, more open, and more entangled than any finite formal system we can build.** Three structural walls stop equations from reproducing the whole world:

### Wall 1 — Open boundaries (the Frame Problem)

To write a set $S$ and a state vector $\mathbf{x} = (x_1, \dots, x_n)$, you must **close the list of variables**. A planet orbiting a star in vacuum plays nicely: mass, separation, and velocity capture 99.9999% of the motion ([[Exoplanets]]). Now try closing the variable list for a teenager walking into a classroom after a bad argument at home, a sudden rainstorm, and a friend's quiet glance. No finite fence contains every fact that might suddenly become decisive ten seconds from now. *Closing the fence makes the equation solvable — by throwing away the real cause.*

### Wall 2 — Reflexivity & moving targets

Planets do not read Newton's *Principia* and change their orbits in response. Humans and living systems do. The moment you formalise *"good teaching"* or *"deep understanding"* into a rigid formula — say, minutes spoken, quiz score, or lines of code written — people optimize the formula instead of the underlying reality (**Goodhart's Law**, the proxy-signal failure in [[You Are a Reinforcement Learner]]). A formula that worked yesterday breaks *because* it was written down.

### Wall 3 — Open-textured concepts without sharp membership

Ask whether $7 \in \{\text{prime numbers}\}$: crisp yes. Now ask whether a gesture was *"gentle"*, a compromise was *"fair"*, a proof was *"elegant"*, or a student is *"ready for a harder challenge"*. These concepts do not live inside binary fences — their boundaries shift legitimately with history, tone, culture, and stakes. Demanding a crisp threshold (`fairness >= 0.70`) does not clarify the concept; it **caricatures** it.

---

## 4. The Advantage Zone of Fuzzy Reference (模糊所指)

Here is the crucial mental flip: **in the territory beyond the formalisation wall, natural language's fuzziness is not a bug — it is a superior engineering design.**

1. **Ultra-high-bandwidth context compression ([[Compression Is Intelligence]]):**
   When a colleague whispers *"Go easy on him today — he's fragile"*, those seven words do not specify a numerical variable. Instead, they act as a **seed** that unpacks inside a shared human world-model into hundreds of coordinated micro-adjustments — voice warmth, wait time after a question, whether to call on him publicly, how to frame a hint. Specifying that policy in formal `if/else` code would take ten thousand brittle lines and still miss the very moment that mattered.
2. **Graceful survival under novel edge cases ("open texture"):**
   Legal systems survive centuries of unpredictable inventions (from steam trains to autonomous cars) precisely because statutes use **deliberately fuzzy standards** like *"reasonable care"* or *"good faith"* alongside sharp numerical rules like speed limits. A sharp rule breaks silently on any edge case its author failed to imagine; a fuzzy standard bends to meet a brand-new world while keeping its intent intact.
3. **The incubator of all future mathematics:**
   Mathematics does **not** fall from the sky already formalised. Every great formal theory began life as a **fuzzy natural-language metaphor** groping through an unmapped territory:
   - Michael Faraday saw invisible *"lines of force"* stretching like elastic threads — fuzzy imagery that James Clerk Maxwell later tightened into [[Maxwell's Equations]].
   - Alan Turing pictured a *"human clerk with a pencil and squared paper"* — a vivid everyday picture that crystallised into [[Turing Machine]].
   - Claude Shannon began from the everyday feeling of *"surprise"* — and sharpened it into entropy $H = -\sum p_i \log_2 p_i$ ([[Information Theory]]).

   Even today, working with modern AI systems mirrors this exact partnership ([[You're the Architect, the AI is the Bricklayer]]): **natural language carries open-ended intent, taste, and context**, while **formal tests, equations, and linters verify precision where precision is possible.**

---

## 5. Choosing the Right Lens — a working decision guide

Skill in science, engineering, and life is not "always formalize more" and not "distrust math." It is **knowing which zone a problem lives in — and switching lenses cleanly at the boundary**:

| Zone | Reality structure | Winning lens | Classic mistake |
|---|---|---|---|
| **1. Closed formal** | Exact axioms, discrete states (proofs, protocols, circuits) | **Pure mathematics / code** | Hand-waving in prose where a counterexample or bug hides |
| **2. Clean physical** | Dominant variables separate cleanly (orbits, optics, trusses) | **Equations + explicit error budget** ([[When a Model Breaks]]) | Treating a smooth approximation as exact truth outside its regime |
| **3. Hybrid human–physical** | Physical facts tangled with open context (medicine, teaching, product design) | **Both lenses in tandem:** math for hard constraints, fuzzy language for judgment & intent | Replacing clinical/teaching judgment with rigid KPI scores (Goodhart trap) |
| **4. Open-ended meaning** | Values, trust, beauty, early creative exploration | **Natural language, story, and metaphor** ([[Humans Are Story Animals]]) | Premature formalisation that kills the signal to look "scientific" |

### Two contrasting cases — both sides of the blade

- **Case A — When fuzzy reference fails (designing a bridge or an optical bench):**
  **Trigger:** A physical constraint with clear conservation laws and unforgiving failure thresholds. **Tool:** Climb all four rungs of the formalisation ladder. Telling a machinist *"grind the telescope mirror pretty curved"* produces a blurry sphere; writing $x = y^2/(4f)$ ([[Curved Mirrors]]) focuses starlight from billions of light-years away onto a single detector pixel.
- **Case B — When forced formalisation fails (rubric-gaming in a classroom or hospital):**
  **Trigger:** An open-ended human goal ("genuine curiosity" or "compassionate care") compressed into a single numeric score. **Tool:** Keep the hard numbers as *supporting instruments*, never as the sovereign definition. A thermometer ($39.2^\circ\text{C}$) is sharp and indispensable — yet *"the patient looks quietly exhausted and guarded"* carries diagnostic information no single sensor captures, and combining both saves lives.

---

## Check your understanding

1. Trace the **four rungs** from raw childhood instinct to a physics equation (using a concrete example such as planetary orbits or curved mirrors).
2. Why does drawing a sharp set fence ($x \in S$ or $x \notin S$) become a *liability* in open-ended human problems?
3. Explain why a phrase like *"reasonable care"* in law or *"don't push him too hard today"* in teaching outperforms an exhaustive `if/else` rulebook.
4. Give one historical example where a **fuzzy natural-language metaphor** eventually hatched a sharp mathematical theory.

> [!success]- Check your reasoning
> 1. Example ([[Curved Mirrors]]): **Classify** rays hitting the mirror vs stray room light (`Set`) → **Order** object and image positions along an axis in centimetres (`Scale`) → **Map** each object distance $u$ to an image distance $v(u)$ (`Function`) → **Lock the invariant** reflection law into $\frac{1}{u} + \frac{1}{v} = \frac{1}{f}$ (`Equation`).
> 2. Closing a set forces you to enumerate every relevant variable in advance (**Frame Problem**). In open human contexts, decisive factors arise unexpectedly from outside the fence, and binary boundaries strip away the nuance that makes concepts like *"fair"* or *"fragile"* meaningful.
> 3. **High-bandwidth contextual compression + open texture:** a short fuzzy phrase activates a rich shared world-model that adapts seamlessly to unforeseen edge cases without shattering or inviting loophole gaming (**Goodhart's Law**).
> 4. Faraday's *"lines of force"* → [[Maxwell's Equations]]; Turing's *"clerk with squared paper"* → [[Turing Machine]]; Shannon's *"surprise"* → [[Information Theory]].

---

## Common Misconceptions

### 1. "Everything in the universe can be formalised without loss if we just write a big enough equation."

Even where microscopic laws exist, closing boundaries, handling chaos and reflexivity, and capturing open-textured human values mean practical models always discard information. Knowing *what* your model discarded is half of wisdom.

### 2. "Natural language is just sloppy, primitive mathematics."

If fuzziness were merely a flaw, human languages would have evolved into rigid predicate logic tens of thousands of years ago. Instead, fuzzy reference survived and flourished because it solves a problem formal logic cannot: coordinating minds rapidly across an open, unpredictable world.

### 3. "Because equations cannot capture everything, equations are just arbitrary opinions."

The opposite trap! Inside the sharp-fence zone, equations are ruthlessly testable against nature ([[Laws and Theorems]]). A plane flies and a mirror focuses starlight because the map locks onto real invariants of the territory. Respecting the boundary honours *both* lenses.

---

## Connections

- **The genesis spine:** [[Set]] — the first instinct (classify & order) that starts the formalisation ladder; [[Function]] — wiring Domain to Range so physics and computation can grow; [[Laws and Theorems]] — how mathematics and physics verify truth inside the sharp-fence zone.
- **Modelling & representation siblings (teach together):** [[When a Model Breaks]] — diagnosing a model that stops earning its keep *inside* the quantitative zone; [[Change the Representation]] — switching between formal representations; [[Compression Is Intelligence]] — why a seven-word fuzzy seed can unpack more useful policy than a thousand rigid rules.
- **Human & AI companions:** [[You Are a Reinforcement Learner]] — proxy-signal failure and Goodhart's Law when rigid metrics hijack learning; [[Humans Are Story Animals]] — why causal narrative carries context better than bare lists; [[You're the Architect, the AI is the Bricklayer]] — combining natural-language intent with formal automated verification.
