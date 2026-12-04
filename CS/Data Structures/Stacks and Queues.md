---
chinese: 栈与队列 (zhàn yǔ duìliè)
aliases:
  - 栈与队列
prerequisites:
  - "[[Arrays]]"
leads_to:
  - "[[Heaps and Priority Queues]]"
  - "[[Graphs]]"
  - "[[Linked List]]"
  - "[[Recursion]]"
tags:
  - subject/computer-science
  - domain/data-structures
  - level/A-Level
  - curriculum/Cambridge-9618
  - syllabus/9618-10-4
  - syllabus/9618-19-1
  - curriculum/IB-CS
  - syllabus/IB-CS-B2-2
  - type/deep
  - misconception/top-starts-at-zero
  - misconception/pop-erases-the-value
  - misconception/linear-queue-reuses-space
  - misconception/full-and-empty-look-alike
  - misconception/any-structure-would-do
---

# Stacks and Queues 栈与队列

> *Close twenty browser tabs, then reopen them — they come back in reverse order. Nobody wrote a "reverse the tabs" feature; the reversal falls out of the structure they were stored in. You have been using stacks and queues all your life: every Ctrl-Z, every Back button, every printer that serves the person who asked first. The demystifying core is simple: an array-backed stack needs an array and one boundary index; an array-backed queue needs an array and two indices (plus a count or spare slot once wrapped into a ring). Everything else — the guarantees, the traces, the bugs — grows from those indices and the discipline they enforce.*

## 中文锚点


食堂里，洗好的餐盘摞在一起：新盘子放在最上面，取的时候也先取最上面那只，所以最后放的最先走。这就是栈。打饭的队伍正好相反：新来的站队尾，先来的先打到饭，这就是队列。关键不在东西装进了什么容器，而在下一次该轮到谁：撤销刚才的操作，要先退回最近那一步；按顺序打印作业，就该先处理最早交来的那份。

## Vocabulary

| English | 中文 | one-line meaning |
|---|---|---|
| abstract data type (ADT) | 抽象数据类型 | a collection of data **plus the set of operations allowed on it** |
| stack | 栈 / 堆栈 | last in, first out — one open end |
| push / pop | 入栈（压栈）/ 出栈（弹栈） | add to the top / remove from the top |
| top pointer | 栈顶指针 | index of the current top item (`-1` when empty under 0-based indexing) |
| LIFO | 后进先出 | last in, first out |
| queue | 队列 | first in, first out — add at one end, remove at the other |
| enqueue / dequeue | 入队 / 出队 | join at the rear / leave from the front |
| front (head) / rear (tail) | 队头 / 队尾 | where items leave / where items join |
| FIFO | 先进先出 | first in, first out |
| circular queue | 循环队列 | the array bent into a ring so freed space is reused |
| overflow / underflow | 上溢 / 下溢 | pushing into a full structure / popping from an empty one |

## The problems, before the tools

A structure chosen before its problem is a superstition — so, first, the problems.

**The stack's problem is interruption.** Real work interrupts itself: reading a chapter you chase a footnote, mid-footnote you look up a definition — and when the definition is done you are back in the footnote, and when the footnote is done, back in the chapter. Nobody legislated that order; **nesting forces it**: the most recently interrupted thing is always the first you *can* resume, because everything newer had to finish first. Brackets inside brackets, functions calling functions, an undo history, your twenty tabs — wherever work nests, a last-in-first-out shape already exists *in the problem*. The stack doesn't impose LIFO; it **names** it.

**The queue's problem is mismatched speeds.** Two machines meet and one is faster: fingers versus the CPU, ten laptops versus one printer, a thousand requests versus one server. The surplus must wait somewhere — and if the waiting is to be *fair*, nobody overtaken and nothing starved, then departures must copy arrivals. First-in-first-out is what fairness looks like once you build it; the waiting line ran the world's bakeries for millennia before anyone coded one.

That is the hunter's reading of this whole bay: **these structures are discovered, not invented.** Each is the shape of an invariant already present in the world — the resume order that nesting fixes, the arrival order that fairness fixes — and once that shape is visible, you can recognise it inside the next problem you meet before writing a line of code.

## What an ADT actually is

The syllabus definition is compact and worth memorising as-is: an **abstract data type is a collection of data together with a set of operations on that data**. The second half is the point. An array lets you touch any cell any time; an ADT deliberately *takes freedoms away* — the stack forbids everything except touching the top, the queue forbids everything except joining at the rear and leaving from the front — and in exchange for each freedom surrendered you receive a **guarantee**. Restrict access to one end and you are *guaranteed* reverse order out. Restrict to opposite ends and you are *guaranteed* arrival order out. The discipline is not a limitation of these structures; the discipline **is** the product.

"Abstract" means the promise is separate from the machinery: *what* the operations do is fixed, *how* is a private matter. Below we build both structures on fixed-size arrays first, then **prove the abstraction by swapping engines** — keeping the same LIFO/FIFO order contract on a dynamically resizing list, and later on [[Linked List]]'s nodes.

> [!tip] Reading signpost · 阶段停靠路标
> - **AS (`9618` §10.4):** focus on features, LIFO vs FIFO scenario justification, pointer/array state traces, and why a circular queue beats a non-shifting linear queue — AS explicitly excludes writing code for these ADTs.
> - **A2 (`9618` §19.1) & IB CS (`B2.2.3–B2.2.4`):** master the guarded `push`/`pop`/`enqueue`/`dequeue` implementations, pointer-convention edge cases, and engine trade-offs (fixed array vs dynamic list vs linked nodes).

## The stack — an array and one integer

![[stacks-queues-two-integers.svg|700]]

A stack is an array `Contents[0..Max-1]` plus one integer, `Top` — the index of the most recently added item. All the traffic happens at that one end: **push** to add, **pop** to remove, **LIFO** (last in, first out) as the resulting law. The plate pile in the canteen: new plates land on top, the next plate taken *is* the newest one there.

**The keystone detail: `Top` starts at −1, not 0.** `Top` holds the index of the current top item — so what value says "there is no top item"? Not 0: index 0 is a perfectly valid cell, and `Top = 0` must mean "one item, sitting in cell 0." The honest empty-marker is a value that *cannot* be a real index: **−1**. Push then becomes *increment, then store*; pop becomes *read, then decrement* — and the two motions are exact mirrors:

```python
class Stack:
    def __init__(self, max_size):
        self.contents = [None] * max_size   # the array
        self.max = max_size
        self.top = -1                       # the one integer

    def push(self, item):
        if self.top == self.max - 1:        # full? refuse: overflow
            return False
        self.top += 1                       # increment, then store
        self.contents[self.top] = item
        return True

    def pop(self):
        if self.top == -1:                  # empty? refuse: underflow
            return -1
        value = self.contents[self.top]     # read, then decrement
        self.top -= 1
        return value
```

Notice what pop does **not** do: it never erases `Contents[Top]`. The value stays in the array as a ghost; it is merely *unreachable*, because the only legal door is `Top` and `Top` has moved past it. The next push will overwrite it. Given the contents of `Contents[0..Top]`, `Top` alone defines the active boundary — which is why a trace question asks for `Top` alongside the array cells to specify the stack completely.

## The queue — an array and two integers

A queue is an array plus **two** boundary integers — `HeadPointer` (the front: where items *leave*) and `TailPointer` (the rear: where items *join*), initialised to match the chosen pointer convention. One pointer per door: **enqueue** at the tail, **dequeue** at the head, **FIFO** (first in, first out) as the law. The canteen line itself, this time: you join at the back, you are served from the front, and *nobody overtakes* — that no-overtaking promise is precisely what the structure sells.

The two disciplines differ by exactly one decision — *which end do removals use?* Same end as additions: stack. Opposite end: queue. Everything downstream (reversal vs preservation of order, undo vs fairness) follows from that single choice.

## The bug a non-shifting linear queue has — and the ring that fixes it

Run a plain fixed-array queue without shifting elements: enqueue, dequeue, enqueue, dequeue. Every enqueue moves `TailPointer` right; every dequeue moves `HeadPointer` right; **neither ever moves left**. Even a queue holding only two live items *walks up the array* like an inchworm, leaving a wasteland of dequeued ghost-cells behind it, until `TailPointer` hits the end wall. Now the array refuses new arrivals while nearly empty: no room at the right wall, almost nothing inside, and reusable cells behind `HeadPointer` that the pointers never revisit.

![[stacks-queues-circular.mp4]]

Shuffling every surviving item one cell left on each dequeue reuses the space, at the price of $O(n)$ copies per removal. The $O(1)$ fix is geometric: **bend the array into a ring.** When a pointer steps past the last cell, wrap it back to cell 0 with modulo arithmetic:

```python
tail = (tail + 1) % max_size
```

This is the **circular queue**. Pointer conventions matter:
- **Next-free-slot convention:** `tail` points at the *next empty cell* to write (`head = 0`, `tail = 0` when empty). Both empty and full then produce `head == tail`.
- **Last-occupied-slot convention (used below):** `tail` points at the *most recently added item* (`head = 0`, `tail = -1` initially), and `enqueue` advances `tail` **before** storing. Here `head == tail` means *one item*, while both empty (`count == 0`) and full (`count == max`) satisfy `(tail + 1) % max == head`.

Keeping `count` explicitly (`count == 0` for empty, `count == max` for full) removes the wrap-around ambiguity under either convention. An alternative ring design omits `count` and sacrifices one array slot so full stops one step short of empty; never mix tests from two different conventions.

```python
class CircularQueue:
    def __init__(self, max_size):
        self.contents = [None] * max_size
        self.max = max_size
        self.head = 0                    # HeadPointer: where items leave
        self.tail = -1                   # TailPointer: where items join
        self.count = 0                   # the tie-breaker

    def enqueue(self, item):
        if self.count == self.max:       # overflow
            return False
        self.tail = (self.tail + 1) % self.max
        self.contents[self.tail] = item
        self.count += 1
        return True

    def dequeue(self):
        if self.count == 0:              # underflow
            return -1
        value = self.contents[self.head]
        self.head = (self.head + 1) % self.max
        self.count -= 1
        return value
```

## Overflow and underflow — guard before you move

Every bounded operation above opens with a refusal check. **Overflow**: adding to a full structure. **Underflow**: removing from an empty one. Trace questions steer into these boundary states deliberately, and algorithm-writing questions expect the capacity/empty guard *before* any pointer moves. Treat the check as the operation's first half: *a push asks "is there room?" before writing; a pop asks "is there anything?" before reading.*

One subtlety worth catching early: `pop` and `dequeue` above signal "empty" by returning **−1** — a value *inside* the integer return type. That works only when the problem contract promises that stored data are non-negative; the sentinel lives **in-band**, and if `−1` were valid payload data, a genuine item and an underflow error would look identical. General-purpose libraries avoid in-band sentinels by raising an exception (`IndexError`) or returning a `(ok, value)` pair — always check what domain the question promises for its data before picking an empty-return sentinel. ([[Compilers and Interpreters]] meets the same idea from the other side: a design is safe only relative to its stated contract.)

## Proof of the "A" — same ordering promise, different machinery

If "abstract" means the ordering discipline is separate from the storage engine, swap the engine and watch the LIFO behaviour survive — no fixed array, no `max`, no explicit `top`:

```python
class DynamicStack:                 # same LIFO order, dynamic backing list
    def __init__(self):
        self.items = []             # Python's dynamic array handles resizing

    def push(self, item):
        self.items.append(item)
        return True                 # no fixed max_size cap (grows until memory runs out)

    def pop(self):
        if not self.items:
            return -1
        return self.items.pop()
```

Push in, pop out, LIFO holds identically. Notice both what stays invariant and where the boundary contract differs: the ordering promise is identical, while capacity behaviour shifts — the fixed-array engine has a hard `max_size` ceiling where `push` returns `False` in $O(1)$ worst-case time, whereas the dynamic-list engine reallocates automatically (amortised $O(1)$ `push`, bounded only by available memory), and [[Linked List]]'s node-and-pointer engine allocates one node per push with neither a fixed array ceiling nor bulk reallocation copies. That separation of *what order the operations guarantee* from *how storage is managed underneath* is §19.1d's core idea: building one ADT on top of built-in types or other ADTs.

## Which one? — reading the situation

When a question asks you to **justify** a stack or a queue for a scenario, ask one invariant question: **does the situation care about *recency* or about *arrival order*?** — is the underlying shape *nesting* or *waiting*?

| the situation rewards… | structure | canonical examples |
|---|---|---|
| the most recent thing first (recency) | **stack** | undo (Ctrl-Z), the Back button, reversing a sequence, matched brackets `([{}])`, backtracking out of a maze |
| first come, first served (fairness) | **queue** | print jobs, the keyboard buffer, simulation of any waiting line, requests to a server, breadth-first exploration |

A complete justification names three things: the ordering discipline (LIFO or FIFO), how that matches the scenario's causal need, and what would go wrong under the opposite structure ("a stack would print the most recently submitted document first, starving earlier jobs").

## Where you have already met both

- **The stack's second citizenship** is the most important object in computing you've never directly seen: **the call stack**. Every running program keeps its function calls on a stack — [[Recursion]] traces `factorial(4)`'s frames pushing and popping, [[Compilers and Interpreters]] evaluates RPN by pushing operands and popping pairs, and *stack overflow* names bounded-stack overflow happening to a program's own call-frame region. [[Memory Allocation and the Heap]] measures the stack region alongside the heap.
- **The queue's second citizenship** is [[Operating Systems]]: the scheduler's **ready queue** (First-Come-First-Served is FIFO turned into scheduling policy), the printer's **spool queue**, and the **keyboard buffer** — a circular queue quietly wrapping while you type ahead of a busy machine.

## Worked examples

### Example 1 (AS — trace a bounded stack)

> An empty stack has `Max = 5` and 0-based `Top = -1`. State the value of `Top` and the logical stack contents after: `Push(8)`, `Push(3)`, `Push(5)`, `Pop()`, `Push(9)`, `Pop()`, `Pop()`.

*Trigger:* sequence of `Push`/`Pop` operations on a 0-based bounded stack starting empty. *Tool:* `Top` starts at `-1`; `Push` increments `Top` then writes `Contents[Top]`; `Pop` reads `Contents[Top]` then decrements `Top`.

| operation | Top after | active stack (`Contents[0..Top]`, bottom → top) |
|---|---|---|
| — | −1 | *empty* |
| Push(8) | 0 | 8 |
| Push(3) | 1 | 8, 3 |
| Push(5) | 2 | 8, 3, 5 |
| Pop() → 5 | 1 | 8, 3 |
| Push(9) | 2 | 8, 3, 9 |
| Pop() → 9 | 1 | 8, 3 |
| Pop() → 3 | 0 | 8 |

Final answer: `Top = 0`, one active item (`8`). *(Cell `1` still physically holds a ghost `3` in memory — unreachable through `Top`, waiting to be overwritten by the next `Push`.)*

### Example 2 (A2 §19.1c — write a guarded `pop`)

> A stack of positive integers is stored in `Contents[0..19]` with `Top` marking the top item (`−1` when empty). Write a `pop()` routine that returns the top item, or `−1` if the stack is empty.

*Trigger:* pop from an array-backed stack of positive integers with an explicit empty sentinel. *Tool:* underflow guard (`top == -1`) before array access, then read-before-decrement.

```python
def pop(self):
    if self.top == -1:
        return -1
    value = self.contents[self.top]
    self.top -= 1
    return value
```

*Trigger:* justifying why `-1` is safe to return on underflow. *Tool:* domain contract check — the specification restricts stored items to **positive** integers, so `-1` is out-of-band relative to valid data. (For exam papers asking pseudocode, translate keywords via [[Cambridge Pseudocode]]; the guard-then-move logic is identical.)

### Example 3 (A2 — trace wrap-around on a circular queue)

> A circular queue uses `Contents[0..3]` (`Max = 4`), with `HeadPointer = 2`, `TailPointer = 3` (last occupied slot), `NumberInQueue = 2`. Trace `Enqueue(7)`, `Enqueue(4)`, `Dequeue()`, `Enqueue(6)`, and state all three variables afterwards.

*Trigger:* fixed-size circular queue whose `TailPointer` is already at the last array index `Max - 1 = 3`. *Tool:* modulo wrap-around `(p + 1) % 4` on pointer advance, and `NumberInQueue` (`0` vs `4`) for underflow/overflow checks.

- `Enqueue(7)`: `NumberInQueue < 4` → `TailPointer ← (3 + 1) % 4 = 0`, store `7` at index `0`, `NumberInQueue = 3`.
- `Enqueue(4)`: `NumberInQueue < 4` → `TailPointer ← (0 + 1) % 4 = 1`, store `4` at index `1`, `NumberInQueue = 4` (**now full**).
- `Dequeue()`: `NumberInQueue > 0` → read `Contents[2]`, `HeadPointer ← (2 + 1) % 4 = 3`, `NumberInQueue = 3`.
- `Enqueue(6)`: `NumberInQueue < 4` → `TailPointer ← (1 + 1) % 4 = 2`, store `6` at index `2`, `NumberInQueue = 4`.

Final state: `HeadPointer = 3`, `TailPointer = 2`, `NumberInQueue = 4` — the tail has wrapped past index `3` and caught up right behind `HeadPointer`.

## Check your understanding

1. In Example 3's final state (`Max = 4`, `HeadPointer = 3`, `TailPointer = 2`, `NumberInQueue = 4`), what happens on `Enqueue(11)`? Now suppose all four items are dequeued one by one — what are `HeadPointer`, `TailPointer`, and `NumberInQueue` at the end? Notice the relationship between `HeadPointer` and `TailPointer` in both states!
2. A weather logger pushes hourly Celsius temperatures onto the `Stack` from Example 2 (`pop()` returns `-1` when empty). What bug will strike in winter, and how should the `pop` interface be redesigned?
3. A web browser records visited pages for its **Back** button and also buffers incoming network chunks for a live audio stream. Choose stack or queue for each job and state what would go wrong if you swapped them.

> [!success]- Check your reasoning
> 1. **`Enqueue(11)` refuses with overflow (`False`)** because `NumberInQueue == 4 == Max`; pointers stay unchanged. After four `Dequeue()` calls, `HeadPointer` advances four times `(3 → 0 → 1 → 2 → 3)`, so **`HeadPointer = 3`, `TailPointer = 2`, `NumberInQueue = 0`**. Notice the punchline: under the last-occupied-tail convention, **full and empty have the exact same pointer pair `(Head = 3, Tail = 2)`** — only `NumberInQueue` tells them apart!
> 2. **A real temperature of `-1 °C` is indistinguishable from stack underflow.** Fix the contract by raising an exception on empty (`IndexError`), returning `None` in Python, or (in typed pseudocode) returning a `BOOLEAN` success flag while passing the popped integer via a `BYREF` parameter.
> 3. **Back button → Stack (LIFO):** clicking Back must return to the *most recently* left page (a queue would teleport you back to the very first tab you opened this morning). **Audio stream buffer → Queue (FIFO):** audio packets must play in *arrival order* (a stack would play the newest chunk backwards over older chunks, scrambling speech).

## Common Misconceptions

### 1. "`Top` starts at 0"

Then what does `Top = 0` mean — empty, or one item in cell 0? When `Top` stores the index of the current top item in a 0-based array, `0` is a valid cell, so the empty marker must be an *impossible* index: `−1` (push = increment **then** store; pop = read **then** decrement). *(If a question instead defines `Top` as the **next free slot**, empty starts at `0` and push stores **then** increments — always read the question's pointer definition first.)*

### 2. "Pop removes the value from the array"

Pop moves `Top`; the old value stays in memory as an unreachable ghost until a later `Push` overwrites it. **Fix:** trace the active range `0..Top` rather than wiping array cells unless the code explicitly clears them.

### 3. "When an item leaves a non-shifting linear queue, the space is reused"

Not unless you either shift every remaining item left ($O(n)$) or wrap around (`MOD`). Without either, both pointers only move right, stranding dequeued cells behind `HeadPointer` until `TailPointer` hits the end wall even when the queue holds almost nothing.

### 4. "You can always tell full from empty in a circular queue by comparing `HeadPointer` and `TailPointer` alone"

Without either a `count` variable or a sacrificed empty slot, **empty and full produce the exact same pointer relationship** — and which relationship that is depends on the pointer convention! When `TailPointer` marks the *next free slot*, both empty and full land on `HeadPointer == TailPointer`. When `TailPointer` marks the *last occupied slot* (as in `CircularQueue` above), `HeadPointer == TailPointer` actually means **one item** in the queue, while *both* empty and full satisfy `(TailPointer + 1) % Max == HeadPointer`. **Fix:** check which convention the code uses, and rely on `count` (or a reserved spare slot) to separate full from empty.

### 5. "Stack or queue — either would work here"

Only if reversal versus arrival order makes zero difference, which is almost never true. **Fix:** ask *recency or arrival order?* and state concretely what the wrong choice would break (printing the newest job first; undoing the oldest edit).

## Exam Notes

### Cambridge 9618 — §10.4 (AS), 2027–29

The named ADTs are stacks, queues and linked lists. Explain their features, justify their use for a scenario, use them to store/add/edit/delete data, and describe their array implementations. The syllabus explicitly excludes writing pseudocode for these structures at this AS stage. Trace the supplied pointer convention: a top index and a next-free index have different empty values.

### Cambridge 9618 — §19.1 (A2)

Construct insertion and deletion algorithms for stacks and queues; explain implementations using built-in types or other ADTs. The circular-queue implementation above provides a concrete bounded-array example. Include full/empty handling when required by the task, and trace the given count and pointer conventions consistently. §19.2 also names stacks and unwinding in the implementation of recursion.

Use the language or notation requested by the question. [[Cambridge Pseudocode]] supplies the examination dialect; the runnable Python here teaches the operations. Examples 1–3 above are teaching examples, with no specific paper or mark scheme attributed to them; neither a fixed mark allocation nor a particular variable name is guaranteed by the syllabus.

### IB Computer Science — first assessment 2027

**B2.2.3 explicitly names stacks**, including push, pop, peek and isEmpty, their performance/memory implications and selection for a problem. **B2.2.4 explicitly names FIFO queues**, including enqueue, dequeue, front and isEmpty, with the same evaluation and selection requirements. These are in the shared SL/HL programming content, not merely a legacy-HL topic or unnamed enrichment.

For the fixed-array examples, `isEmpty` means `top == -1` for the stack and `count == 0` for the queue. `peek` reads `contents[top]`; `front` reads `contents[head]`; both require an empty check and leave state unchanged. Fixed-capacity operations take constant time and reserve storage proportional to capacity; the dynamic-list implementation has amortised append cost and may reallocate. Do not confuse FIFO queue operations with heap-based priority selection in [[Heaps and Priority Queues]].

### Cambridge 0478; AP Computer Science A / Principles

The checked 0478 2026–28 syllabus does not prescribe stacks or queues as named ADTs. AP CSA's current course framework does not prescribe their implementation or library APIs; recursion is adjacent, not an ADT requirement. AP CSP's lists and data abstraction likewise do not prescribe stack/queue machinery. These remain useful examples of ordered processing; a question can supply an unfamiliar context without making the entire implementation a memorisation requirement.

## Beyond the syllabus

> [!info] Building one from the other — §19.1d's favourite party trick
> A queue can be built from **two stacks**: enqueue by pushing onto stack A; dequeue by popping everything from A onto B (reversing it), popping B's top, and pouring back — or, in the efficient version, only re-pouring when B runs dry. Each item crosses at most twice, so the *average* dequeue is still O(1). The trick generalises the central lesson: an ADT is a promise, and promises can be kept by unexpected machinery. (Interviewers have been asking this one for decades.)

> [!info] The wider family
> Loosen one rule and the family grows: a **deque** (double-ended queue) opens both doors both ways; a **priority queue** serves not the earliest arrival but the most urgent one — the structure behind [[Operating Systems]]' priority scheduling, hospital triage, and Dijkstra's algorithm, usually implemented as a *heap*, a structure [[Binary Trees]] is the gateway to.

> [!info] Ring buffers run the real world
> The circular queue's grown-up name is the **ring buffer**, and it is everywhere hardware meets software at mismatched speeds: the keyboard buffer, network cards handing packets to the CPU, audio pipelines feeding a sound chip that must *never* starve. Fixed pre-allocated memory, $O(1)$ at both ends, and zero element shifting make a single-producer/single-consumer ring buffer a standard choice inside an interrupt handler ([[Interrupt Handling]]) where dynamic memory allocation or long locks are unsafe.

## Connections

- **Builds on:** [[Arrays]] — the raw material both implementations discipline; the pointers are array indices.
- **Leads to:** [[Linked List]] — the same promises rebuilt on nodes and pointers, freeing them from fixed size (and §10.4's third named ADT); [[Recursion|The Call Stack]] — the machine's own stack: frames, return addresses, recursion made physical, stack overflow as a lived error.
- **Kindred:** [[Recursion]] — its `factorial(4)` trace is LIFO stack discipline running a program; [[Compilers and Interpreters]] — RPN evaluation is pure push-pop choreography; [[Operating Systems]] — the ready queue, the print spool, and the keyboard's ring buffer; [[Big-O Notation]] — every guarded pointer operation here runs in $O(1)$, which is the whole engineering point.

## LaTeX Reference

| Symbol | LaTeX | Notes |
|--------|-------|-------|
| $O(1)$ | `O(1)` | constant time — push, pop, enqueue, dequeue all qualify |
| $O(n)$ | `O(n)` | the cost of the naive shuffle-forward queue the ring avoids |
