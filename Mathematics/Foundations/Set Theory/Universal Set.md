---
chinese: 全集 (quánjí)
aliases:
  - 全集
prerequisites:
  - "[[Set]]"
  - "[[Element]]"
  - "[[Subset]]"
leads_to:
  - "[[Complement]]"
  - "[[Set Operations]]"
  - "[[Venn Diagram]]"
tags:
  - subject/mathematics
  - domain/set-theory
  - level/pre-IB
  - level/pre-AP
  - curriculum/Cambridge-0580
  - curriculum/IB-AA
  - curriculum/IB-AI
  - syllabus/0580-E1-2
  - curriculum/OxAQA-9260
  - syllabus/9260-N9
  - type/definition
  - type/vocabulary
  - notation/universal-set
  - misconception/universal-set-scope
---

# Universal Set 全集

## Definition

### Formal

The **universal set** is the set of **all** elements under consideration in a given context. Every set being discussed is a subset of the universal set.

If $\xi$ is the universal set and $A$ is any set in the discussion, then:

$$A \subseteq \xi$$

### Intuitive

The universal set is the "world" of the problem. It defines the boundaries — everything you're allowed to talk about lives inside it. If the problem is about numbers from 1 to 20, the universal set is $\{1, 2, 3, \ldots, 20\}$. Anything outside it simply doesn't exist for that problem.

Think of it like a game board: you can place your pieces (sets) anywhere on the board, but nothing goes off the edge.

### 中文锚点 (Chinese Anchor)

在购物软件里搜"不是红色的"东西。如果你正在逛鞋子，出来的是所有不是红色的鞋；如果你在逛整个商城，沙发和牙膏也会一起冒出来。全集就是那个"我们在逛什么"：这道题里所有被讨论的对象组成的集合。其他集合都待在它里面，而它悄悄决定了答案。"$x^2 = 2$ 没有解"这句话，如果全集是整数，这话就对；如果全集是实数，这话就错。所以要先说清全集是什么。英文书里常写成 $\xi$，中文教材写成 $U$。

#### 术语对照

全集：在一个问题中，所有研究对象组成的集合。

- 全集包含所有正在讨论的元素
- 所有其他集合都是全集的子集
- 中文教材用 $U$ 表示全集，英文教材常用 $\xi$（xi）

## Notation

| Context | Symbol | LaTeX | Notes |
|---------|--------|-------|-------|
| Cambridge (IGCSE/A-Level) | $\xi$ | `\xi` | Greek letter xi, pronounced "ksee" |
| IB, AP, most textbooks | $U$ | `U` | More common internationally |
| Chinese textbooks | $U$ | `U` | 全集 |
| Some older texts | $\Omega$ | `\Omega` | Rare, but appears in probability contexts |

> [!info] Why does Cambridge use $\xi$?
> It's a historical convention specific to the Cambridge exam board. Students moving to IB or A-Level will need to switch to $U$. The concept is identical — only the letter changes. Get comfortable with both from day one.

## Key Properties

### Every set is a subset of the universal set

$$A \subseteq \xi \quad \text{for all sets } A \text{ in the problem}$$

### The complement is defined relative to the universal set

$$A' = \{x : x \in \xi \text{ and } x \notin A\}$$

The complement of $A$ is "everything in the universe that's NOT in $A$." Without a universal set, "complement" has no meaning. See [[Complement]].

### The universal set is context-dependent

This is what makes it different from other sets — it changes with the problem:

| Problem context | Universal set |
|----------------|---------------|
| "Numbers from 1 to 10" | $\xi = \{1, 2, 3, \ldots, 10\}$ |
| "Letters of the alphabet" | $\xi = \{a, b, c, \ldots, z\}$ |
| "Students in Year 10" | $\xi = \{\text{all Year 10 students}\}$ |
| "Real numbers" | $\xi = \mathbb{R}$ |

## Common Misconceptions (Teaching Notes)

### 1. "The universal set contains EVERYTHING"

No — it contains everything **relevant to the problem**. It's not "the set of all things in the universe." In fact, the idea of "the set of all sets" leads to paradoxes ([[Stories/Russell's Paradox in the Post|Russell's Paradox]]) — the reason axiomatic set theory (ZFC) only lets you carve a subset out of a set you *already* have, never conjure a universe of everything. For IGCSE purposes: the universal set is always defined explicitly in the question.

### 2. Forgetting to check what $\xi$ is

Students jump into Venn diagram questions without reading the definition of $\xi$. This leads to wrong complements and wrong counts. **Always** read the universal set definition first.

### 3. Confusing the symbol

Students who learned with $U$ panic when they see $\xi$ on a Cambridge paper, and vice versa. Drill both.

### 4. Thinking the universal set is special

It's just a set — it follows all the same rules. It has elements, subsets, cardinality. It's "special" only in that it's the biggest set in the room.

## Exam Notes

### Cambridge 0580

- The universal set is always defined explicitly in the question: "$\xi = \{1, 2, 3, \ldots, 20\}$"
- Written as $\xi$ (a curly script E) — students must recognise this symbol
- Essential for: Venn diagram problems, complement questions, "find $n(\xi)$"
- Usually appears in the first line of a set theory question

### OxAQA 9260 (N9)

- The universal set is part of the N9 set-notation row alongside $\cup$, $\cap$, complement and Venn diagrams; as at 0580 it is always stated in the question, and $\xi$ is the symbol used.

### IB (AA / AI) and AP

- **Not examined as a topic.** Neither IB Mathematics course nor AP has a set-theory unit; the universal set appears only as the sample space $U$ inside probability questions, where $P(A') = 1 - P(A)$ is the complement relative to it. Learn the symbol here; meet it there.

## Connections

- **Parent concepts:** [[Set]], [[Subset]]
- **Depends on this:** [[Complement]] — can't define $A'$ without $\xi$
- **Visual:** [[Venn Diagram]] — the rectangle is the universal set
- **Number systems:** [[Number Sets (Vocab)|Number Sets]] — $\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$, with $\mathbb{R}$ often serving as the universal set
- **Probability:** [[Probability Basics]] — the sample space is the universal set of outcomes
- **CS bridge:** In databases, the universal set is the full table; queries return subsets

---

## LaTeX Reference

| Symbol | LaTeX | Notes |
|--------|-------|-------|
| $\xi$ | `\xi` | Xi — Cambridge universal set |
| $U$ | `U` | Universal set (IB, AP, CN) |
| $\Omega$ | `\Omega` | Capital omega (probability sample space) |
| $A'$ | `A'` | Complement of $A$ (relative to $\xi$) |
| $\subseteq$ | `\subseteq` | Every set $\subseteq \xi$ |
| $\mathbb{R}$ | `\mathbb{R}` | Real numbers (common universal set) |
| $\ldots$ | `\ldots` | Ellipsis in $\{1, 2, \ldots, 20\}$ |
| $\leq$ | `\leq` | Less than or equal |
