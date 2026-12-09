---
chinese: 集合 (jíhé)
aliases:
  - 集合
prerequisites: []
leads_to:
  - "[[Element]]"
  - "[[Subset]]"
  - "[[Empty Set]]"
  - "[[Set Operations]]"
  - "[[Venn Diagram]]"
  - "[[Cardinality]]"
  - "[[Set-Builder Notation]]"
  - "[[Natural Numbers]]"
  - "[[Function]]"
  - "[[Logic]]"
  - "[[Chain of Thought]]"
  - "[[Complement]]"
  - "[[Intersection]]"
  - "[[Number Sets (Vocab)]]"
  - "[[Probability Basics]]"
  - "[[Union]]"
  - "[[Universal Set]]"
  - "[[From Instinct to Equations]]"
tags:
  - subject/mathematics
  - domain/set-theory
  - level/IGCSE
  - level/pre-IB
  - level/pre-AP
  - curriculum/Cambridge-0580
  - curriculum/IB-AA
  - curriculum/IB-AI
  - curriculum/OxAQA-9260
  - syllabus/0580-E1-2
  - syllabus/9260-N9
  - type/deep
  - type/definition
  - notation/curly-braces
  - notation/empty-set
  - notation/universal-set
  - misconception/set-vs-list
  - misconception/empty-set-confusion
  - misconception/notation-mixing
  - misconception/vague-boundary
---

# Set 集合

> *Long before you ever saw an equation, your brain already mastered the two instincts that built all of mathematics: **classifying** (sorting things into baskets by what belongs together) and **ordering** (lining things up from smallest to largest or earliest to latest). A **set** is the pure mathematics of the first instinct — drawing a sharp fence around what belongs. Add order to sets, pair an input set (a domain) to an output set (a range), and you get [[Function|functions]]; make the input set time or space, and physics itself grows right out of the page. You can enter the rest of mathematics and science from anywhere curiosity pulls you, but this is the high ground where you can see the whole map.*

## Definition

### Formal

A **set** is a **well-defined**, **unordered** collection of **distinct** objects, called **elements** (or **members**).

- **Well-defined (确定性):** given any object $x$, it is unambiguously true or false whether $x$ belongs to the set ($x \in A$ or $x \notin A$).
- **Unordered (无序性):** rearranging the elements never changes the set — $\{1, 2, 3\} = \{3, 1, 2\}$.
- **Distinct (互异性):** duplicates collapse — $\{1, 1, 2, 2\} = \{1, 2\}$.

### Intuitive — Classify first, then Order, then Connect

Why does a set refuse to care about order or duplicates? Not because mathematicians like weird rules, but because **a set is pure classification**.

When you ask *"who is in my phone contacts?"* or *"which LEGO bricks are red?"*, only **membership** matters. Saving your best friend twice does not give you two friends, and sorting your contacts alphabetically versus by surname does not change *who* is in your phone. The moment you also care about *who comes first* or *how many times something repeats*, you have stepped from **classification** (`Set`) to **ordering** (`Line`, `Sequence`, or Python `list`).

![[set-genesis-spine.svg|750]]

Watch how the whole scientific world grows from those two simple instincts:

1. **Classify → `Set`:** draw clean boundaries (`even numbers`, `valid inputs`, `database rows`, `events in probability`).
2. **Order → `Number Line & Sequence`:** rank elements along a line (`1 < 2 < 3`, [[Ordering and Inequalities Notation (Vocab)|ordering and inequalities]], [[Sequences]], [[Sorting]]).
3. **Connect two sets → `[[Function]]`:** match each element of an input set (**domain**) to exactly one element of an output set (**range**).
4. **Measure the physical world → Physics:** let the domain be **time** $t$ or **position** $x$, and let the range be **height** $h(t)$, **velocity** $v(t)$, or **temperature** $T(x)$ — suddenly kinematics, fields, and calculus are just functions between ordered sets of measurements!

### 中文锚点

孩子在见过任何公式之前，天生就在做两件事：**分类**（把积木按颜色分进篮子，或者把熟人存进手机通讯录）和**排序**（把书从矮到高排成一排，或者把事情分出先后）。**集合**抓的正是“分类”这件事。既然只关心某样东西算不算篮子里的成员，谁先放进去谁后放进去就无所谓（无序性），把同一个朋友在通讯录里存两遍也不会多出一个朋友（互异性）；而且边界必须说清楚，比如“身高超过 180 厘米的人”才算集合，含糊的“高个子”就不算。等把“分类”（集合）和“排序”（数轴、数列）合在一起，再把定义域（输入集合）里的每个输入对应到值域（输出集合）里的一个输出，函数就诞生了；当定义域换成时间或空间、值域换成位置或温度，物理学也就顺理成章地长了出来。

![[set-classify-and-order-comic.webp|740]]

---

## Key Vocabulary

| English | 中文 | Meaning / gotcha |
|---|---|---|
| set | 集合 | a well-defined, unordered collection of distinct objects |
| element / member ($x \in A$) | 元素 | an object belonging to a set ([[Element]]) |
| empty set ($\emptyset$ or $\{\}$) | 空集 | the unique set containing zero elements ([[Empty Set]]) |
| universal set ($\xi$ or $U$) | 全集 | the outer boundary containing all objects under discussion ([[Universal Set]]) |
| cardinality ($n(A)$ or $\lvert A \rvert$) | 基数 / 元素个数 | how many distinct elements are in $A$ ([[Cardinality]]) |
| subset ($A \subseteq B$) | 子集 | every element of $A$ also belongs to $B$ ([[Subset]]) |
| roster notation | 列举法 | listing every element inside braces: $\{2, 4, 6, 8\}$ |
| set-builder notation | 描述法 | stating the membership rule: $\{x \mid x > 0,\; x \in \mathbb{Z}\}$ ([[Set-Builder Notation]]) |

> [!warning] Notation Trap — $\xi$ vs $U$
> Cambridge IGCSE (`0580`) uses the Greek letter **$\xi$** (xi) for the universal set, while IB, OxAQA (`9260`), and Chinese textbooks use **$U$** (全集). Likewise, Cambridge sometimes writes $\subset$ where other boards write $\subseteq$ — always check whether the question allows equality.

---

## 1. The three defining rules — and why each is forced by classification

1. **Well-definedness (sharp fence):** *"The set of tall people in Chengdu"* is **not** a set, because two observers can disagree on whether a 176 cm person belongs. *"The set of people in Chengdu taller than $180\text{ cm}$"* **is** a set — every person gets a crisp yes or no.
2. **Unorderedness (no rank inside the basket):** $\{2, 5, 9\} = \{9, 2, 5\}$. If you *need* rank — such as the coordinates $(2, 5)$ versus $(5, 2)$ — you use an **ordered pair** with round brackets `(...)`, not curly braces `{...}`.
3. **No duplicates (membership is yes/no, not a tally):** $\{a, a, b, b, b\} = \{a, b\}$, so $n(\{a, a, b\}) = 2$, not $3$.

### Ways to write a set

| Form | Example | Best used when |
|---|---|---|
| **Roster (list)** | $A = \{2, 3, 5, 7\}$ | the set is small and finite |
| **Ellipsis** | $\mathbb{N} = \{0, 1, 2, 3, \dots\}$ | an obvious infinite pattern (note: $\mathbb{N}$ includes $0$) |
| **Set-builder** | $B = \{x \in \mathbb{Z} : -2 \le x < 3\}$ | describing a rule cleanly without listing every member |

---

## 2. Classify versus Order — in live Python

Programming makes the split between **classification (`set`)** and **ordering (`list`)** tangible in four lines of Python:

```python
# Ordering (list): keeps position AND duplicates
ordered_scores = [90, 75, 90, 100]
print("List:", ordered_scores, "| length =", len(ordered_scores))  # [90, 75, 90, 100] | 4

# Classification (set): only membership matters — duplicates vanish, order irrelevant
unique_scores = {90, 75, 90, 100}
print("Set: ", unique_scores, "| size =", len(unique_scores))      # {90, 100, 75} | 3
print("Equal regardless of order?", {1, 2, 3} == {3, 1, 2})        # True
print("List cares about order?   ", [1, 2, 3] == [3, 1, 2])        # False
```

Notice the engineering payoff too (see [[Hash Tables]]): because a Python `set` only tracks membership, testing `x in unique_scores` takes $O(1)$ average time, whereas scanning an unsorted `list` takes $O(n)$!

> [!info] Beyond syllabus — Can you build *Order* purely out of *Sets*?
> Recall that a set has no built-in order. Remarkably, Kazimierz Kuratowski (1921) proved you do not even need a separate axiom for order: you can define the **ordered pair** $(a, b)$ purely as the set $\{\{a\},\; \{a, b\}\}$! The first entry $a$ is recoverable as the element inside the singleton $\{a\}$, and the second entry $b$ is whatever remains. Once ordered pairs exist, **relations**, **orderings** ($\le$), **functions** (sets of ordered pairs $(x, f(x))$), and the entire **real number line** can be constructed out of nothing but sets — though trying to define *"the set of all sets that do not contain themselves"* breaks naive set theory (see [[Russell's Paradox in the Post]]).

---

## Where this is the working tool

- **Database tables and SQL queries:** A relational database ([[Relational Databases]], [[SQL]]) treats tables as sets of records; `SELECT DISTINCT` enforces set uniqueness, `WHERE` acts as set-builder notation, and `ORDER BY` explicitly layers **sorting** on top of the classified result.
- **Probability and Venn diagrams:** Every event in [[Probability Basics]] is a **set of outcomes** inside the sample space $\xi$, so "A and B" is literally set intersection $A \cap B$ and "A or B" is union $A \cup B$.
- **Domains of physical laws:** Every equation in physics specifies an input set (domain) where the law holds — e.g. kinetic energy $E_k(v) = \frac{1}{2}mv^2$ on $v \in [0, c)$ — before predicting an output in the range.

---

## Worked examples

### Example 1: Translating set-builder notation into roster form and cardinality

Given the universal set $\xi = \{x \in \mathbb{Z} : 1 \le x \le 12\}$, list the elements of $A = \{x \in \xi : x \text{ is a prime number}\}$ and $B = \{x \in \xi : x \text{ is a multiple of } 3\}$, then find $n(A)$ and $n(A \cap B)$.

*Trigger:* Set-builder rules over a finite integer universal set $\xi$. *Tool:* Well-defined membership test (§1) applied element by element across $\xi = \{1, 2, \dots, 12\}$.

- **Step 1 — Test each $x \in \xi$ for $A$ (prime):** $1$ is *not* prime (only one factor); the primes up to $12$ are $2, 3, 5, 7, 11$. So $A = \{2, 3, 5, 7, 11\}$ and $n(A) = 5$.
- **Step 2 — Test each $x \in \xi$ for $B$ (multiple of $3$):** $B = \{3, 6, 9, 12\}$.
- **Step 3 — Find $A \cap B$ (elements in *both* sets):** only $3$ appears in both, so $A \cap B = \{3\}$ and $n(A \cap B) = 1$.

---

### Example 2: Deciding Set vs Ordered List vs Not Well-Defined

Classify each collection as **(i) a valid set**, **(ii) an ordered sequence/list (not a set)**, or **(iii) not well-defined**:
1. The letters used in the word `BANANA` (ignoring repeats).
2. Your 4-digit phone passcode `1-2-2-9`.
3. The best songs released this year.

*Trigger:* Each item tests one of the three defining pillars (duplicates, order, sharp boundary). *Tool:* The three classification rules (§1).

1. **Valid set:** `{'B', 'A', 'N'}` — sharp rule, repeats collapse (`size = 3`), order irrelevant.
2. **Ordered list (not a set):** `1-2-2-9` differs from `9-2-2-1` and uses `2` twice — both order and duplicates carry information!
3. **Not well-defined:** "best" has no objective membership rule, so it is not a mathematical set.

---

## Check your understanding

1. Are $\{1, 2, 2, 3\}$ and $\{3, 1, 2\}$ the same set? What is $n(\{1, 2, 2, 3\})$?
2. Explain in one sentence why $\emptyset \neq \{\emptyset\}$, and state both $n(\emptyset)$ and $n(\{\emptyset\})$.
3. Give one real-life example where **classification (a set)** is the right model, and one where **ordering (a list/sequence)** is essential.
4. Let $A = \{x \in \mathbb{Z} : x^2 < 10\}$. List $A$ in roster form and find $n(A)$.

> [!success]- Check your reasoning
> 1. **Yes**, they are the exact same set $\{1, 2, 3\}$, because sets ignore both order and duplicates; $n(\{1, 2, 2, 3\}) = 3$.
> 2. $\emptyset$ is an empty basket containing nothing ($n(\emptyset) = 0$), whereas $\{\emptyset\}$ is a basket containing **one item** — namely an empty basket ($n(\{\emptyset\}) = 1$).
> 3. **Set:** the distinct ingredients needed for a recipe, or unique attendees on a guest list. **Ordered list:** a race finish order, a password, or a sequence of steps in an algorithm.
> 4. Integers whose square is strictly less than $10$ are $-3, -2, -1, 0, 1, 2, 3$ (do not forget negative integers and $0$!). So $A = \{-3, -2, -1, 0, 1, 2, 3\}$ and $n(A) = 7$.

---

## Common Misconceptions

### 1. "A set is just a list in curly brackets."

No — a list cares about position (`[1, 2] != [2, 1]`) and keeps repeats (`[2, 2]` has length 2). A set only records **membership**: `{1, 2} = {2, 1}` and `{2, 2} = {2}` has size 1. Whenever order or repeat counts matter, switch to a tuple, sequence, or list.

### 2. "$\emptyset$ and $\{\emptyset\}$ mean the same thing."

Count the elements inside the outer braces: $\emptyset$ has **$0$** elements (an empty bag), while $\{\emptyset\}$ has **$1$** element (a bag holding an empty bag inside it). Never write $\{\emptyset\}$ when you mean the empty set — write either $\emptyset$ or $\{\}$.

### 3. "Any group of things I can describe in words is a set."

Only if the boundary is **objective**. "Students who scored at least 80%" is a valid set; "smart students" is not, because membership has no sharp yes/no test.

### 4. "Writing $\in$ and $\subseteq$ interchangeably."

Use **$\in$** between an **element** and a set ($3 \in \{1, 2, 3\}$), and **$\subseteq$** between a **set** and a set ($\{3\} \subseteq \{1, 2, 3\}$). Writing $3 \subseteq \{1, 2, 3\}$ or $\{3\} \in \{1, 2, 3\}$ mixes up a single item with a basket holding that item!

---

## Exam Notes

### Cambridge 0580 Extended (§E1.2)

- Sets appear on **Paper 2** and **Paper 4** (typically 2–3 marks per sub-part), paired closely with [[Venn Diagram]] and probability.
- Expect roster listings from set-builder rules over $\xi$, finding $n(A)$, $n(A \cap B)$, $n(A \cup B')$, and shading Venn regions.
- Cambridge uses $\xi$ for the universal set and $A'$ for complement.

### Oxford AQA 9260 (§N9)

- Examined across **Paper 1E** and **Paper 2E**: $n(A)$, $A'$, $\cup$, $\cap$, $U$, and Venn diagrams.

### IB Mathematics AA / AI

- Neither route has a standalone set-theory unit, but set notation ($\in$, $\cup$, $\cap$, $A'$, $U$, $\mathbb{N}, \mathbb{Z}, \mathbb{Q}, \mathbb{R}$) is assumed everywhere as the language of domains, ranges, and probability (SL 4.5).

### Where it is *not* examined

- **Cambridge 0606 (Add Maths), 9709, 9231** and **AP Calculus AB / BC** do not examine set theory as a standalone topic (they assume basic set-builder and interval notation for domains and solution sets).

---

## Connections

- **Immediate family:** [[Element]], [[Subset]], [[Empty Set]], [[Universal Set]], [[Cardinality]], [[Set-Builder Notation]].
- **Operations & visuals:** [[Union]], [[Intersection]], [[Complement]], [[Set Operations]], [[Venn Diagram]].
- **Adding Order (Instinct 2):** [[Number Sets (Vocab)]], [[Natural Numbers]], [[Ordering and Inequalities Notation (Vocab)|ordering and inequalities]], [[Sequences]], [[Sorting]].
- **Connecting two sets → Physics & Calculus:** [[Function]] — pairs an input set (domain) to an output set (range), where physics laws live; [[Probability Basics]] — events as sets of outcomes.
- **Logic & CS bridges:** [[Logic]], [[Boolean Algebra]] ($\cap \leftrightarrow$ AND, $\cup \leftrightarrow$ OR, $' \leftrightarrow$ NOT), [[User-Defined Data Types]] (Python `set`), [[Relational Databases]] & [[SQL]].
- **Story companion:** [[Russell's Paradox in the Post]] — what happens when you push naive "any rule defines a set" too far!

---

## LaTeX Reference

| Symbol | LaTeX | Notes |
|---|---|---|
| $\{\ \}$ | `\{\ \}` | Curly braces (escaped in LaTeX) |
| $\emptyset$ | `\emptyset` | Empty set (also `\varnothing`) |
| $\in$, $\notin$ | `\in`, `\notin` | Element of / not an element of |
| $\xi$, $U$ | `\xi`, `U` | Universal set (Cambridge vs IB/OxAQA/Chinese) |
| $n(A)$, $\lvert A \rvert$ | `n(A)`, `\lvert A \rvert` | Cardinality (use `\lvert \rvert` inside tables) |
