---
chinese: 三元线性方程组 (sānyuán xiànxìng fāngchéngzǔ)
aliases:
  - 三元线性方程组
prerequisites:
  - "[[Matrix]]"
  - "[[Determinants and Inverses]]"
  - "[[Planes in 3D]]"
  - "[[Simultaneous Equations (Vocab)]]"
  - "[[Kirchhoff's Laws]]"
leads_to: []
teach_together:
  - "[[X-rays and CT]]"
tags:
  - subject/mathematics
  - domain/matrices
  - domain/geometry
  - level/A-Level
  - level/IB
  - curriculum/Cambridge-9231
  - curriculum/IB-AI
  - syllabus/9231-2-2
  - type/definition
  - type/technique
  - notation/matrix
  - misconception/singular-means-no-solution
  - misconception/stopping-at-two-equations
  - misconception/inconsistent-means-parallel
  - type/deep
---

# Linear Systems in 3D 三元线性方程组

> *Stand in the corner of a room. Two walls meet in a vertical line; the floor cuts that line in a single point, and that point — the corner — is pinned by all three surfaces at once. Now pick up an open book and look at its pages: three pages, no corner anywhere, because all of them pass through the same spine. Now look at a Toblerone box: three long faces, each pair meeting in an edge, the three edges perfectly parallel — and no point on all three faces at all.*
>
> *Three equations in three unknowns are three planes, and solving the system is asking which of these rooms you are standing in. One determinant and one elimination answer it.*

## Definition

### Formal

A system of three linear equations in three unknowns, and its matrix form — the syllabus asks for the translation in **both directions**:

$$\begin{cases} a_1 x + b_1 y + c_1 z = d_1 \\ a_2 x + b_2 y + c_2 z = d_2 \\ a_3 x + b_3 y + c_3 z = d_3 \end{cases} \qquad\Longleftrightarrow\qquad \underbrace{\begin{pmatrix} a_1 & b_1 & c_1 \\ a_2 & b_2 & c_2 \\ a_3 & b_3 & c_3 \end{pmatrix}}_{\mathbf{A}} \underbrace{\begin{pmatrix} x \\ y \\ z \end{pmatrix}}_{\mathbf{x}} = \underbrace{\begin{pmatrix} d_1 \\ d_2 \\ d_3 \end{pmatrix}}_{\mathbf{b}}$$

Each **row** of $\mathbf{A}\mathbf{x} = \mathbf{b}$ is one equation; each equation is one **plane** in 3-D space ([[Planes in 3D]] — the coefficients $(a_i, b_i, c_i)$ are that plane's normal vector). The system is called **consistent** if at least one point satisfies all three equations, **inconsistent** if none does.

### Intuitive

A solution is a point lying on all three planes simultaneously — a point where the room's three surfaces meet. Generic planes pin exactly one such point (the corner of the room). But planes can conspire: share a spine like the pages of a book, or fence off a Toblerone prism whose faces never all meet. The algebra mirrors the geometry exactly, and the whole topic is a two-question protocol: **does the determinant vanish?** and, if it does, **do the equations survive elimination in agreement or in contradiction?**

### 中文锚点

环顾你坐着的房间：两面墙交出一条竖直的墙角线，地板再横切这条线，交于墙角那唯一的一个点，三张平面就把这个点死死钉住——这就是三元一次方程组最常见的「唯一解」。可如果换一种摆法，把一本书像扇子一样摊开，让三页纸共用同一条书脊，三张平面便共有整条直线上的点（三张平面同属一个**平面束** sheaf，有无穷多解）；再看三角巧克力盒（**三棱柱** prism）的三个侧面，每两面都交出一条棱，三条棱却彼此平行，空间里根本找不到同时落在三个面上的点（无解）。解三元线性方程组，本质上就是在空间里看这三张平面怎么相交：系数行列式不为零时，三张平面必定交于唯一一点，就像房间的墙角；一旦行列式归零，三个法向量就共面相关，继续消元到底就能看清它们究竟是共用一条书脊，还是像三棱柱或平行平面那样彼此错开、没有公共点。

---

> [!tip] Reading signpost · 阶段停靠路标
> - **IB AI HL (AHL 1.14):** focus on **Definition**, **The bridge**, and recognising the unique / infinitely-many / no-solution trichotomy with technology.
> - **Cambridge 9231 FP2 (§2.2):** read the entire page — setting $\det\mathbf{A} = 0$ for parameters, reducing all three equations to a single two-variable relation, and naming the exact 3D configuration (`sheaf`, `triangular prism`, parallel/coincident planes).

## The bridge — one object, three languages

| Algebra | Matrix | Geometry |
|---|---|---|
| one equation $ax + by + cz = d$ | one row of $\mathbf{A}\mathbf{x} = \mathbf{b}$ | one plane, normal $(a, b, c)$ |
| a solution $(x, y, z)$ | a vector $\mathbf{x}$ with $\mathbf{A}\mathbf{x} = \mathbf{b}$ | a point on all three planes |
| equations proportional (RHS too) | one row a multiple of another | the same plane written twice |
| eliminating a variable | combining rows | slicing the configuration |

Keep all three columns live: exam questions ask in one language and expect the answer in another ("solve" is algebra; "interpret geometrically" is the right-hand column; the marks are for crossing over).

## Question 1 — the determinant

Recall from [[Determinants and Inverses]]: $\det \mathbf{A} \neq 0$ means $\mathbf{A}^{-1}$ exists, and then

$$\mathbf{x} = \mathbf{A}^{-1}\mathbf{b}$$

is *the* solution — exactly one, always, whatever $\mathbf{b}$ is. Geometrically the three planes pin a single point: **the room's corner, the generic case.** A question that says "*show the system has a unique solution*" wants one determinant computed and declared non-zero; no elimination, no solving, done.

$\det \mathbf{A} = 0$ means the matrix crushes 3-D space flat, and two fates become possible — but the determinant **cannot tell you which**. The three normals have become coplanar (that is what the vanishing scalar triple product of the rows says, [[Cross Product]] §scalar triple product), so the planes have lost the independence needed to pin a point. Whether they still share anything depends on the *right-hand sides* — which the determinant never looked at.

## Question 2 — eliminate, and read the verdict

When $\det \mathbf{A} = 0$, the move is exactly what it sounds like: **eliminate one unknown and see what is going on.** The discipline the mark scheme insists on: **use all three equations, and reduce to *one* equation in two unknowns** — combine equations two different ways (e.g. eq₂ − 4·eq₁ and eq₃ − 7·eq₁) so every equation participates, then compare what survives:

- **The two combinations are the same equation.** The third plane brought no new demand: all three pass through one line. **Consistent — infinitely many solutions**, the line of a **sheaf** (or, if two of the original equations were outright proportional, a coincident pair cut by the third — same algebra, slightly different picture).
- **The two combinations contradict** (e.g. $y + 2z = 1$ and $y + 2z = 2$, or the naked $0 = 9$). No point satisfies everything. **Inconsistent — no solutions**: a **prism**, or parallel planes.

Both fates are drawn below — the decision as a flowchart, and every configuration pictured under the census.

Stopping at two equations in two unknowns proves nothing — a real mark scheme awards it M1 A0, because two equations in two unknowns generically *look* solvable; the content is in whether the two independent eliminations **agree**.

To tell the inconsistent geometries apart, look at the **normals**: parallel planes have proportional normal vectors $(a, b, c)$; a prism's three normals are coplanar but no two are parallel — the planes lean like the three faces of the Toblerone box, pairwise meeting in three parallel edges.

![[linear-systems-decision.svg|740]]

## The census — every way three planes can stand

| $\det \mathbf{A}$ | Configuration | Solutions | The tell |
|---|---|---|---|
| $\neq 0$ | three planes pin a point (the corner) | exactly one | the generic case — nothing else to check |
| $= 0$ | **sheaf** 平面束: three distinct planes, one common line | infinitely many (a line) | eliminations agree; no two rows proportional |
| $= 0$ | two planes coincident, third crosses them | infinitely many (a line) | two full rows (RHS included) proportional |
| $= 0$ | three planes coincident | infinitely many (a plane) | all rows proportional, RHS included |
| $= 0$ | **prism** 三棱柱: pairwise meeting, three parallel edge-lines | none | eliminations contradict; no two normals parallel |
| $= 0$ | two (or three) parallel distinct planes | none | proportional normals, RHS breaking the proportion |
| $= 0$ | two coincident planes, third parallel | none | one proportion holds fully, one only in the normals |

![[linear-systems-configurations.svg|860]]

## Worked cases — real Paper 2 questions, every tool named

### Case 1 — the parameter hunt (unique or not)

*The system $6x - ay = 3,\quad 2x - y = 1,\quad x + 5y + 4z = 2$ is given. Find the value of $a$ for which the system does not have a unique solution, and determine the consistency of the system in each case.*

*Trigger:* parameter $a$ sits inside the coefficient matrix and the question asks when uniqueness fails. *Tool:* Question 1 — set $\det \mathbf{A} = 0$, expanded along the column of zeros ([[Determinants and Inverses]]).

$$\det \mathbf{A} = \begin{vmatrix} 6 & -a & 0 \\ 2 & -1 & 0 \\ 1 & 5 & 4 \end{vmatrix} = 4\,(6\cdot(-1) - (-a)\cdot 2) = 8a - 24,$$

zero exactly when $a = 3$. So for $a \neq 3$: unique solution, consistent, three planes pinning a point — say so and stop.

*Trigger:* singular branch $a = 3$ — $\det \mathbf{A} = 0$ cannot distinguish sheaf/coincidence from prism/parallel. *Tool:* Question 2 — compare rows (including RHS) and eliminate. For $a = 3$ the first equation is $6x - 3y = 3$, which is the second equation multiplied by $3$ — **the same plane written twice** (the row proportion includes the right-hand side: $(6, -3, 0 \mid 3) = 3\,(2, -1, 0 \mid 1)$). Two distinct demands remain for three unknowns: $2x - y = 1$ and $x + 5y + 4z = 2$ — two planes meeting in a line. **Consistent, infinitely many solutions.** (Answer both branches; the question asked "in each case".)

### Case 2 — show singular, then name the shape

*Show that the system $x + 2y + 3z = 1,\quad 4x + 5y + 6z = 1,\quad 7x + 8y + 9z = 1$ does not have a unique solution, and interpret the system geometrically.*

*Trigger:* "does not have a unique solution" followed by "interpret geometrically". *Tool:* Question 1 ($\det \mathbf{A} = 0$), then Question 2 using **all three equations** reduced to one relation in two unknowns. $\det \mathbf{A} = 1(45 - 48) - 2(36 - 42) + 3(32 - 35) = -3 + 12 - 9 = 0$ — no unique solution. (The $1$-to-$9$ matrix is the classic singular matrix: each row rises by the same step, $\text{row}_3 - \text{row}_2 = \text{row}_2 - \text{row}_1$, and that dependence *is* the zero determinant.)

*Eliminate $x$ in two independent ways:*

$$\text{eq}_2 - 4\,\text{eq}_1:\ \ -3y - 6z = -3 \ \Rightarrow\ y + 2z = 1, \qquad \text{eq}_3 - 7\,\text{eq}_1:\ \ -6y - 12z = -6 \ \Rightarrow\ y + 2z = 1.$$

Both eliminations deliver **the same equation** — the sheaf's certificate. **The three planes form a sheaf**: they intersect in a common line. (The mark scheme accepts "the three planes intersect along a common line", or a clear sketch; the vocabulary *sheaf* is worth owning anyway.)

*Going one step beyond the asked marks — describe the line.* Set $z = t$: then $y = 1 - 2t$, and eq₁ gives $x = 1 - 2(1 - 2t) - 3t = t - 1$. The spine of the book:

$$\mathbf{r} = \begin{pmatrix} -1 \\ 1 \\ 0 \end{pmatrix} + t\begin{pmatrix} 1 \\ -2 \\ 1 \end{pmatrix} \qquad \text{(check: the direction dots to zero with every normal ✓)}$$

### Case 3 — same planes, different fate: the right-hand side decides

*The system $x - y + 2z = 4,\quad x - y - 3z = b,\quad x - y + 7z = 13$ is given. (i) For $b = -5$, solve the system and interpret geometrically. (ii) Show that for $b \neq -5$ the system is inconsistent, and interpret geometrically.*

All three normals are $(1, -1, k)$ — coplanar (no $x$–$y$ tilt ever differs), so $\det \mathbf{A} = 0$ for *every* $b$: the determinant has said all it will ever say, and the right-hand side now decides everything.

*Trigger:* parameter $b$ lives on the right-hand side of a singular system whose $x - y$ block repeats across all three rows. *Tool:* Question 2 — subtract pairs to eliminate $x - y$ in one step and compare the resulting $z$-equations.

$$\text{eq}_1 - \text{eq}_2:\ \ 5z = 4 - b, \qquad \text{eq}_3 - \text{eq}_1:\ \ 5z = 9.$$

**(i)** $b = -5$: both say $z = \tfrac{9}{5}$ — agreement, the sheaf again. Back-substitute: $x - y = 4 - 2\cdot\tfrac{9}{5} = \tfrac{2}{5}$. The solutions are the whole line $z = \tfrac{9}{5},\ x - y = \tfrac{2}{5}$ — set $y = t$: $\ \mathbf{r} = \left(\tfrac{2}{5},\, 0,\, \tfrac{9}{5}\right) + t\,(1, 1, 0)$. **Three planes with a common line.**

**(ii)** $b \neq -5$: the two eliminations demand $5z = 4 - b$ *and* $5z = 9$ with $4 - b \neq 9$ — a contradiction, **no solutions**. Geometrically: no two normals are parallel (the $k$'s differ), so no planes are parallel — each pair still meets in a line, but the three lines of intersection are parallel and never concur. **The three planes form a triangular prism.**

This case is the deepest lesson in the topic: *the determinant never changed*. Consistency is not a property of $\mathbf{A}$ alone — it is a property of $\mathbf{A}$ *and* $\mathbf{b}$, of the walls *and* where you put them.

## Where this is the working tool

- **$\mathbf{A}\mathbf{x} = \mathbf{b}$ is, by volume, the most-solved problem in computing.** Simulating a bridge under load, a wing in airflow, tomorrow's weather, or a phone's antenna means chopping the object into millions of small elements whose interactions are linear — one gigantic linear system per time-step, solved by refined descendants of exactly the elimination above (the $O(n^3)$ elimination that [[Determinants and Inverses]] notes made matrices computable). A supercomputer's headline benchmark, LINPACK, is literally "how fast can you solve $\mathbf{A}\mathbf{x} = \mathbf{b}$".
- **A CT scanner solves an inconsistent system on purpose.** Each X-ray beam through the body contributes one linear equation in an ideal monochromatic model (attenuation coefficients weighted by path lengths sum to the logarithmic transmission); a scan collects many equations in the unknown pixel attenuation coefficients. [[X-rays and CT]] derives the measurement model. Measurement noise makes the system *inconsistent* — no image satisfies every reading exactly — and the machine answers with **least squares**: the image that misses all the equations by the least total amount. Inconsistency, which the exam treats as an endpoint ("no solutions"), is where real engineering starts negotiating.
- **Circuit analysis is this topic wearing physics clothing.** Kirchhoff's laws turn any resistor network into a linear system — one equation per loop and junction, the currents as unknowns — and a circuit simulator is a linear-system solver in a trench coat. [[Electric Current]] and [[Kirchhoff's Laws]] meet this algebra from the physics direction.

## Common Misconceptions

### 1. "det = 0, so there's no solution"

The determinant vanishing only removes *uniqueness*. The system may still have infinitely many solutions (sheaf) — or none (prism). Half the exam marks live precisely in this distinction.

**Fix:** the two-question protocol as a reflex. Question 1 (determinant) sorts unique from not-unique; only Question 2 (eliminate, compare) sorts consistent from inconsistent. Case 3 above is the cure hardwired: same determinant, both fates.

### 2. Stopping at two equations in two unknowns

Elimination once, then "two equations, two unknowns — solvable, so consistent." But the two survivors may contradict, and if you only formed one of them you never found out. The mark scheme's M1 A0 is written for exactly this script.

**Fix:** two independent eliminations, every equation used, reduced to *one* relation — then the comparison (agree / contradict) *is* the answer.

### 3. "Inconsistent means some planes are parallel"

The prism has **no** parallel planes — every pair meets happily in a line; the three lines are parallel instead, so the meeting point never happens. Students who equate "no solution" with "parallel walls" mislabel every prism question.

**Fix:** the Toblerone box. Then the normals test: parallel planes need proportional *normals*; a prism's normals are coplanar but pairwise unaligned.

### 4. Calling a coincident pair a sheaf

In Case 1's $a = 3$ branch, $6x - 3y = 3$ and $2x - y = 1$ *look* like different equations but are the same plane — a proportion that includes the right-hand side. Two planes, not three; the picture is "one plane cut by another", not three pages of a book.

**Fix:** whenever the determinant dies, scan the rows *with their right-hand sides* for proportional pairs before classifying. Proportional including RHS → coincident; proportional in normals only → parallel.

## Check your understanding

> [!success]- 1. A $3 \times 3$ linear system $\mathbf{A}\mathbf{x} = \mathbf{b}$ has $\det \mathbf{A} = 0$, and no two of the three normal vectors are parallel. What are the **only** two geometric configurations possible, and how do you decide between them?
> Because no two normals are parallel, no planes are parallel or coincident — so the three planes either form a **sheaf** (consistent: infinitely many solutions along one shared spine line) or a **triangular prism** (inconsistent: zero solutions, meeting pairwise in three parallel lines). Eliminate one variable in two independent ways using all three equations: agreement $\Rightarrow$ sheaf; contradiction $\Rightarrow$ prism.

> [!success]- 2. Classify the system $x + y + z = 2,\quad 2x + 2y + 2z = 5,\quad x - y + z = 1$ geometrically without doing full Gaussian elimination.
> Compare row 1 and row 2: the normal vectors $(1, 1, 1)$ and $(2, 2, 2) = 2(1, 1, 1)$ are proportional, whereas the right-hand sides $5 \neq 2 \times 2$ break the proportion. Therefore planes 1 and 2 are **parallel and distinct**, while plane 3 (normal $(1, -1, 1)$) cuts across both — **inconsistent (no solutions)**.

> [!success]- 3. Why does a homogeneous system $\mathbf{A}\mathbf{x} = \mathbf{0}$ with $\det \mathbf{A} = 0$ **never** form a triangular prism?
> Every equation $a_i x + b_i y + c_i z = 0$ is satisfied by the origin $(0, 0, 0)$, so a homogeneous system is **always consistent**. With $(0, 0, 0)$ guaranteed to lie on all three planes, $\det \mathbf{A} = 0$ forces infinitely many solutions (at least a line of solutions through the origin — which is why every eigenvalue $\lambda$ with $\det(\mathbf{A} - \lambda\mathbf{I}) = 0$ possesses a non-zero eigenvector!).

## Exam Notes

### Cambridge 9231 (Further Pure 2, Paper 2 — §2.2)

- The topic's regular shapes, all from real papers: *find the parameter value for which there is no unique solution, then determine consistency in each case*; *show the determinant is zero and interpret geometrically*; *solve the consistent singular system* (answer expected as a point-plus-direction line or with one unknown as parameter); *change only the right-hand side and re-classify* (the sheaf-to-prism flip of Case 3).
- Vocabulary the schemes accept: "sheaf" or "the three planes intersect along a common line" (a clear sketch also earns the mark); "triangular prism" for the pairwise-parallel-lines picture.
- The M1 A0 trap in the schemes' own words: eliminations must "use all three equations to reduce to one equation with two unknowns" — reducing to two equations and stopping earns method only.
- Calculators solve unique systems directly, so pure "solve" marks are rare; the marks are in classification, the geometry words, and parameter work. MF19 offers nothing here (as for all of §2.2 — [[MF19 Reference (9231)]]).

### IB AI HL

AHL 1.14 includes solving systems of up to three linear equations as $\mathbf{A}\mathbf{x} = \mathbf{b}$ with technology, naming the unique / infinitely-many / no-solution trichotomy; the AI flavour is recognising the situation from calculator output rather than hand elimination, and the geometric interpretation is lighter than Cambridge's.

### Where it is *not* examined

Not on Cambridge 9709 or Edexcel IAL Mathematics (both stop at two equations in two unknowns — IAL P1 solves simultaneous equations "by substitution", and even IAL Further's FP3 matrices unit runs determinants → inverses → eigenvalues without ever classifying systems); not on OxAQA 9660 (no matrix content); not on AP Calculus or AP Precalculus; IB AA has no matrices at any level. Like its sibling topic, a Further-Mathematics marker.

## Connections

- **Imaging companion:** [[X-rays and CT]] — measured projections become constraints on an unknown interior.

- **Parent:** [[Planes in 3D]] — supplies the planes, their normals, and the two-planes-meet-in-a-line fact; its three-floors-pin-a-corner picture is Question 1's geometry, and the sheaf/prism configurations named there get their full algebra here.
- **Proof ingredient:** [[Determinants and Inverses]] — Question 1 *is* the singularity test, and $\mathbf{x} = \mathbf{A}^{-1}\mathbf{b}$ is the unique-case solution; the vanishing determinant as coplanar rows is the scalar triple product of [[Cross Product]].
- **Sibling:** [[Eigenvalues and Eigenvectors]] — the other half of the same syllabus section, and the same engine underneath: an eigenvector solves the singular system $(\mathbf{A} - \lambda\mathbf{I})\mathbf{e} = \mathbf{0}$, which is the "infinitely many solutions" case with $\mathbf{b} = \mathbf{0}$ (a homogeneous system is always consistent — the origin is on every plane through the origin — so the only question is whether it has *more* than the trivial solution, and $\det = 0$ says yes: the eigenvector line is a sheaf spine through the origin).
- **Foundation:** [[Matrix]], [[Simultaneous Equations (Vocab)]] — the $2\times2$ foundation lifted one dimension into space.
- **For 9231 students:** [[MF19 Reference (9231)]] — nothing from this topic is on the formula sheet.

---

## LaTeX Reference

| Symbol | LaTeX | Notes |
|--------|-------|-------|
| $\mathbf{A}\mathbf{x} = \mathbf{b}$ | `\mathbf{A}\mathbf{x} = \mathbf{b}` | the matrix form |
| $\det \mathbf{A}$ | `\det \mathbf{A}` | Question 1 |
| $\begin{vmatrix} \cdot \end{vmatrix}$ | `\begin{vmatrix} ... \end{vmatrix}` | determinant bars |
| $\mathbf{r} = \mathbf{a} + t\mathbf{d}$ | `\mathbf{r} = \mathbf{a} + t\mathbf{d}` | the sheaf's line, point plus direction |
| $\text{eq}_2 - 4\,\text{eq}_1$ | `\text{eq}_2 - 4\,\text{eq}_1` | naming an elimination step |
