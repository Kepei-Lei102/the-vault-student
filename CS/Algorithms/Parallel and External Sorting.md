---
chinese: 并行排序与外部排序 (bìngxíng páixù yǔ wàibù páixù)
aliases:
  - 并行排序与外部排序
prerequisites:
  - "[[Sorting]]"
  - "[[Recursion]]"
  - "[[Big-O Notation]]"
leads_to:
  - "[[Concurrency]]"
  - "[[Dual-Core Craft]]"
  - "[[The True IO Bound]]"
teach_together:
  - "[[Heaps and Priority Queues]]"
tags:
  - subject/computer-science
  - domain/algorithms
  - domain/sorting
  - domain/parallel-computing
  - level/A-Level
  - curriculum/Cambridge-9618
  - type/deep
  - type/algorithm
  - notation/python
  - misconception/parallel-always-faster
  - misconception/more-cores-proportional-speedup
  - misconception/parallelism-reduces-work
  - misconception/python-threads-parallelize
---

# Parallel and External Sorting 并行排序与外部排序

> *[[Sorting]] taught five ways to order a list that fits in memory on one processor. Real systems break both of those assumptions: a phone has 8 cores sitting idle, a database has to sort a file far larger than its RAM, and Google sorts petabytes across thousands of machines. The question is what sorting becomes when you have **many workers** (parallel) or **too much data for memory** (external) — and it answers the question [[Sorting]] left hanging: why does industry quietly lean on **merge sort** at scale? The surprise at the centre is that throwing more cores at a problem can make it **slower**, and that even when it helps, ten cores almost never give you ten times the speed.*

## Definition — two ways "bigger" breaks an ordinary sort

A textbook sort assumes one processor and that the whole array fits in memory. Drop either assumption and you get a different problem:

- **Parallel sorting** — many processors (cores, or whole machines) sort *at the same time*, then combine their results. The goal is **wall-clock time**: finish sooner by doing work simultaneously.
- **External sorting** — the data is far too big to hold in RAM, so it lives on disk (or across disks), and the sort is organised to **minimise slow disk reads/writes** rather than comparisons.

Both problems have the same hero, and it is not the single-core champion quicksort — it is **merge sort**, because its two halves are *completely independent*: they can be sorted on different cores or streamed off different disks and then stitched together by a merge. That independence is the structural property the construction below exploits.

### 中文锚点

一大摞收据要按编号排好，可以请几个人各排一摞，最后再把几摞排好的收据合起来；要是桌子太小摆不下，就一次只摆一摞，排好一摞收起来，最后再一批批合并。一个办法是请更多帮手，另一个办法是绕开桌面大小的限制，但不管用哪种，最后都得想好怎么合。分堆、搬来搬去、等别人干完，这些都要花时间，所以收据只有十几张的时候，叫来一群人反而可能更慢。

---

> [!tip] Reading signpost · 阶段停靠路标
> - **Cambridge 9618 (§15.1 MIMD/parallel processing) & AP CSP (Topic 4.3):** focus on **the crossover** (coordination overhead vs problem size), **Amdahl's law** (serial bottleneck ceiling), and **work vs wall-clock time**; implementing multiprocessing or heap-based external merge sort in code is enrichment.
> - **Cambridge 0478 / IB CS / AP CSA:** sequential sorting only on exams ([[Sorting]]); read **External sorting** and **$k$-way merge** as the real-world systems bridge behind [[Heaps and Priority Queues]] and database `ORDER BY`.

## Why merge sort is the one that scales

Recall from [[Sorting]] that merge sort **splits** the list in half, **recursively sorts each half**, then **merges** the two sorted halves. The split makes no decisions about *values* — it just cuts the array in two. So the two halves share nothing; sorting the left half cannot affect the right. That is exactly the property you need to hand the halves to different workers:

- **Fork:** split the array into one chunk per core.
- **Sort:** every core runs an ordinary sort on its own chunk, all at the same time.
- **Join:** merge the sorted chunks back together.

This is the **fork–join** pattern, and merge sort's recursion tree (see [[Recursion]]) *is* the fork–join tree. Quicksort, the single-core speed king, resists this: its **partition** step has to scan and rearrange the whole array around a pivot *before* it knows where to cut, and a bad pivot can hand one worker almost everything and the others nothing. Merge sort splits blindly and evenly, so the work divides cleanly. That is why the languages that prize predictability default to a merge-based sort (Python's and Java's Timsort).

## Parallelism is not free — the crossover

Here is the result that surprises everyone the first time. The plot below is **measured data** from [`parallel-sort-benchmark.py`](parallel-sort-benchmark.py) on a 10-core Apple Silicon Mac running CPython 3.11 (`multiprocessing` with `spawn`): the *same* pure-Python merge sort run sequentially (one process) and in parallel (ten worker processes), across dataset sizes from $100$ to $10\text{ million}$.

![[parallel-sort-crossover.svg|680]]

Read the two curves. The sequential line is almost straight on log–log axes — that is the familiar $n\log n$ cost growing steadily. The parallel line is **flat** at about $0.07\,\text{s}$ across every small input: sorting $100$ numbers takes this multiprocessing driver nearly the *same* time as sorting $10{,}000$, because at those sizes it is paying a **fixed coordination overhead** — spawning ten fresh Python interpreter processes, slicing the list, pickling and copying each chunk across inter-process pipes, and merging the results back.

So for small data the setup dwarfs the sort: at $N=100$ this process-pool run was about **880× slower** than one core, and the two curves cross near $N \approx 60{,}000$, reaching **5.08× faster** at $10\text{ million}$.

The animation makes the symmetry vivid — the *same ten workers*, 5× slower on a small job and 5× faster on a big one:

![[parallel-sort-race.mp4]]

**Separate the universal principle from the implementation numbers.** Every parallel system has *some* crossover $N_0$ below which coordination costs more than the saved work, so a UI sorting a few dozen to-do items should never spin up workers. Where $N_0$ sits, however, depends heavily on the runtime: CPython `multiprocessing` (`spawn` + pickle copying) pays $\sim 70\,\text{ms}$, pushing $N_0$ to $\sim 6 \times 10^4$, whereas a persistent shared-memory thread pool in C++, Rust, or Java (OpenMP, Rayon, `ForkJoinPool`) forks tasks in microseconds without copying the array, moving the crossover down by orders of magnitude (often $N_0 \sim 10^3$–$10^4$). Always **measure** the crossover on your actual stack rather than memorising one threshold.

## Amdahl's law — why ten cores don't give ten times

If ten cores cooperate perfectly, the work should finish in one-tenth the time: a **10× speed-up**. At $N = 10^7$ our benchmark reached **5.08×**. Where did the other half go?

![[parallel-sort-speedup.svg|680]]

The answer is **Amdahl's law**, the central ceiling of fixed-size parallel computing. Whenever some fraction $(1-p)$ of a program's execution remains **serial** — running on one worker while the other $c - 1$ wait — that serial step sets a hard upper bound on speed-up. In our simple benchmark driver (`list(heapq.merge(*sorted_chunks))`), both inter-process data copying and the **final 10-way merge run sequentially in the parent process** (a design choice of this naive driver — Beyond Syllabus below shows how a *parallel merge* splits the merge step too!).

Write $p$ for the parallelisable fraction of runtime and $(1-p)$ for the serial fraction. With $c$ cores, the parallel part shrinks to $p/c$ while the serial part stays $(1-p)$, giving

$$\boxed{\;S(c) = \dfrac{1}{(1-p) + \dfrac{p}{c}}\;}$$

Fitting the $N = 10^7$ measurement ($S = 5.08$ at $c = 10$) gives an effective $p \approx 0.89$: about **89% of runtime parallelised and ~11% remained serial** (merge + IPC). Send the core count to infinity ($c \to \infty$) and the formula hits a wall:

$$S_{\max} = \frac{1}{1-p} \approx \frac{1}{0.11} \approx 9\times.$$

With that sequential merge left untouched, even a thousand cores could never pass ~9×. The whole craft of high-performance parallel sorting is **shrinking $1-p$** — eliminating copies via shared memory and parallelising the merge itself.

## Work versus wall-clock time — the information lower bound

When a problem gets confusing, [[Forward Reading and Problem Discovery|ask what cannot shrink]]. By the decision-tree lower bound of [[Sorting]] and [[Information Theory]], *any* comparison sort — on one core or a thousand — must perform $\Omega(n\log n)$ comparisons in the worst and average case. Adding cores **never reduces total comparisons below the optimal sequential work**; at best, a **work-efficient** parallel sort performs $\Theta(n\log n)$ total operations overlapped across cores.

In our fork–join merge sort, sequential merge sort on $N = 10^6$ random floats performed **$18.67\text{ million}$** comparisons; splitting into $10$ chunks and finishing with a $10$-way heap merge keeps total work in the exact same $\Theta(n\log n)$ regime (differing only slightly in how the top $\log_2 10$ levels compare elements inside the $10$-way min-heap versus binary merges). Some parallel algorithms even perform *more* total work than the sequential champion (for instance, bitonic sort below does $\Theta(n\log^2 n)$ comparisons) in exchange for shorter critical-path span or branch-free hardware execution. Parallelism buys **wall-clock time** by overlapping operations — never by escaping the work lower bound, and always at the price of coordination overhead.

## External sorting — when the data won't fit in memory

Now the second wall. Suppose you must sort a **1 TB** file on a machine with **16 GB** of RAM. You cannot load it, so the in-memory sorts simply do not apply. The cost that matters is no longer comparisons — it is **disk I/O**, because reading from disk is thousands of times slower than reading from RAM. **External merge sort** is the standard answer, and it is merge sort again, reshaped around the memory limit:

1. **Sort runs.** Read as much of the file as fits in RAM (say 16 GB), sort that chunk in memory with an ordinary fast sort, and write the sorted chunk back to disk as a **"run."** Repeat until the whole file has become, say, 64 sorted runs on disk.
2. **Merge runs.** Open all 64 runs at once and do a **$k$-way merge**: keep one small buffer per run, repeatedly take the smallest element across the buffer fronts, and stream the merged output to disk. A **min-heap** — the structure behind a [[Heaps and Priority Queues|priority queue]] — finds the smallest of the $k$ fronts in $\log k$ time, however large each run is.

The merge only ever holds $k$ small buffers in memory, never the whole file — so 1 TB sorts in 16 GB. The design goal is to **minimise the number of passes over the data** (each pass is a full read + write of 1 TB), which is why real systems tune the run size and the merge fan-out $k$ carefully. This is exactly how a database executes `ORDER BY` on a table bigger than RAM, and how the Unix `sort` command handles enormous files.

### The $k$-way merge, in code

The heart of every external (and parallel) merge sort is the **$k$-way merge**: fold $k$ already-sorted streams into one. The trick is a **min-heap** holding the current *front* element of each run — so the smallest of all $k$ fronts is always one `pop` away, and each output element costs only $\log k$, no matter how large the runs are:

```python
import heapq

def k_way_merge(runs):
    """Merge k already-sorted sequences into one sorted list.
    A min-heap holds one 'front' per run, so each output element is O(log k)."""
    heap = []                                  # entries: (value, run_index, position)
    for i, run in enumerate(runs):
        if run:                                # seed the heap with each run's first element
            heapq.heappush(heap, (run[0], i, 0))
    out = []
    while heap:
        value, i, pos = heapq.heappop(heap)    # smallest front across all k runs
        out.append(value)
        if pos + 1 < len(runs[i]):             # refill from the SAME run, keeping it sorted
            heapq.heappush(heap, (runs[i][pos + 1], i, pos + 1))
    return out

runs = [[1, 5, 9], [2, 3, 8], [4, 6, 7]]
print(k_way_merge(runs))                       # -> [1, 2, 3, 4, 5, 6, 7, 8, 9]
```

The `run_index` in each heap entry is a tiebreaker (so equal values never force Python to compare anything awkward) *and* tells you which run to refill from. In a real external sort the `runs` are **files on disk** read a buffer at a time, not lists in memory, so the heap never holds more than $k$ elements however large the file. Python ships exactly this as `heapq.merge(*runs)` — a lazy $k$-way merge over any iterables — which is what the benchmark used to stitch the parallel chunks back together.

The animation traces the merge step by step: the heap's **root** is always the smallest of the four fronts, so it leaves to the output; the next element of that run rises into the root; and a **sift-down** (swapping with the smaller child until order is restored) re-floats the new minimum to the top. Watch the output fill in perfect sorted order while the heap never holds more than $k=4$ items.

![[parallel-sort-kway-merge.mp4]]

## Sorting at planetary scale — MapReduce

Push further: the data is so big it does not fit on **one machine's disks**. Now you spread it across a cluster, and sorting becomes a *distributed* problem. The famous **MapReduce** model (and its descendants like Spark) has a hidden sort at its heart — the **shuffle** phase, which groups every key together, is a giant distributed sort across the network. The benchmark **TeraSort** measures exactly this: how fast a cluster can sort a terabyte (the record is seconds). The shape is *still* the same idea — partition the data across machines, sort each partition locally, merge — just with the network as the new bottleneck the way disk was for external sort and the merge was for parallel sort.

> [!info] Credit
> The thread running through this page — that parallel and external merge sort are a primary reason industry leans on merge at scale — comes from **Modric Wang**, who first pushed the point in [[Sorting]]. Thanks, Modric.

## The benchmark, in numbers

Data from `parallel-sort-benchmark.py` (mean of repeated runs, 10-core Apple Silicon Mac, CPython 3.11 `spawn` pool; sequential merge-sort comparison count shown in the right column):

| N | sequential | parallel (10 cores) | speed-up | sequential comparisons |
|---:|---:|---:|---:|---:|
| 100 | 0.00008 s | 0.071 s | 0.001× (880× slower) | 540 |
| 10,000 | 0.014 s | 0.069 s | 0.20× (5× slower) | 120,000 |
| 100,000 | 0.168 s | 0.114 s | 1.48× | 1,540,000 |
| 1,000,000 | 2.03 s | 0.47 s | 4.30× | 18,700,000 |
| 10,000,000 | 24.9 s | 4.90 s | 5.08× | — |

The ~70 ms `spawn`+IPC floor at small $N$, the crossover near $60{,}000$ for this Python driver, and the Amdahl ceiling from its sequential final merge are all visible in one table.

## Common Misconceptions

### 1. "More cores means proportionally more speed"
Amdahl's law forbids it whenever a serial bottleneck remains. If $(1-p) \approx 11\%$ of runtime stays serial, 10 cores buy ~5× and infinitely many cores cap out at ~9× — until you redesign the algorithm to shrink the serial part (e.g. parallelising the merge).

### 2. "Parallel is always faster — it's more power"
Only above the runtime's crossover $N_0$. Below it, spawning/synchronising workers and moving data costs more than the overlapped work saves ($880\times$ slower at $N=100$ in CPython `multiprocessing`). Measure the crossover on your target language and hardware rather than guessing it.

### 3. "Parallelism reduces total algorithmic work"
Parallelism never beats the sequential $\Omega(n\log n)$ comparison lower bound: a work-efficient parallel sort still performs $\Theta(n\log n)$ total comparisons (and some data-parallel sorts like bitonic sort perform *more* work, $\Theta(n\log^2 n)$, to reduce span). Parallelism reduces **wall-clock time** by overlapping independent operations across cores.

### 4. "Standard Python `threading` will parallelize my pure-Python sort"
In **standard GIL-enabled CPython**, the **Global Interpreter Lock (GIL)** allows only one thread to execute Python bytecode at a time, so `threading` gives no multi-core speed-up on pure-Python CPU-bound code. To use multiple cores from Python you either call native C/Rust code that releases the GIL (such as `numpy`), use Python 3.13+'s optional free-threaded (`--disable-gil`) runtime, or use **`multiprocessing`** — whose separate processes and pickle copying explain the ~70 ms startup floor above.

### 5. "External sorting is just running a normal sort on a file"
The point of external sorting is not the comparisons — it is **minimising sequential disk passes**, because random disk/SSD page faults are orders of magnitude slower than streaming sequential runs through RAM buffers.

## Check your understanding

> [!success]- 1. A parallel program has $p = 0.80$ ($80\%$ parallelisable, $20\%$ strictly serial). Using Amdahl's law, find the speed-up on $c = 4$ cores and the maximum possible speed-up as $c \to \infty$.
> - At $c = 4$: $S(4) = \dfrac{1}{(1 - 0.80) + 0.80/4} = \dfrac{1}{0.20 + 0.20} = \mathbf{2.5\times}$.
> - As $c \to \infty$: $S_{\max} = \dfrac{1}{1 - 0.80} = \mathbf{5\times}$ — even a thousand cores can never exceed a $5\times$ speed-up unless the $20\%$ serial bottleneck is reduced.

> [!success]- 2. You need to sort a $200\text{ GB}$ log file on a server with $8\text{ GB}$ of available RAM. Outline how external merge sort solves this and why a min-heap of size $k$ is used in Phase 2.
> **Phase 1 (run generation):** read $8\text{ GB}$ chunks into RAM, sort each chunk in memory, and write $k \approx 25$ sorted run files back to disk. **Phase 2 ($k$-way merge):** open buffered readers on all $25$ runs simultaneously and push each run's front item into a $25$-element **min-heap**; repeatedly pop the global minimum to an output buffer and push the next item from that same run ($O(\log k)$ per item), sorting the entire $200\text{ GB}$ in just two full sequential read/write passes while using well under $8\text{ GB}$ of RAM.

> [!success]- 3. Why did our 10-core Python `multiprocessing` sort run slower than 1 core for $N = 1000$, and why would a C++ shared-memory thread pool have a much lower crossover $N$?
> Spawning 10 separate Python processes plus pickling/copying lists across process boundaries costs ~70 ms of fixed IPC/startup overhead, whereas sorting 1,000 items on 1 core takes ~1 ms. A C++ thread pool reuses already-running threads in shared memory (zero process creation, zero array copying), cutting coordination overhead from tens of milliseconds to microseconds.

## Exam Notes

### Cambridge 9618 — §§15.1 and 19.1

§15.1 requires understanding computer architectures (SISD, SIMD, MISD, MIMD) and massively parallel computers. The parallel-work/serial-bottleneck explanation supports that understanding. §19.1 names bubble and insertion sort; implementing a parallel merge sort or external merge sort, and deriving Amdahl's law, are not named requirements. Do not reduce §15.1's “show understanding” to memorising acronyms.

### Cambridge 0478 — §7.4

The specified standard algorithms include **linear search and bubble sort**, not insertion sort and binary search. Implementing parallel or external sorting is not specified. §2.1 does use “parallel” for data transmission; that is a different topic from parallel computation. Storage knowledge helps motivate external sorting without making its implementation an IGCSE requirement.

### IB Computer Science — first assessment 2027

B2.4.3 requires bubble and selection sort; B2.4.4 (HL) includes recursive algorithms such as quicksort. A1.1 covers multi-core architecture. Parallel/external sort implementations and the named Amdahl/Gustafson laws are not specified outcomes; use them as extensions to the assessed architecture and algorithm concepts. B2.4 is broader than a list of four search/sort names.

### AP Computer Science A — Topics 4.15–4.17

The Fall 2025 CED covers selection/insertion sort, recursion and recursive search/sort including merge sort. **Sequential merge sort is assessed; parallel execution and disk-run merging are not the same requirement.** Parallel sorting implementations, thread coordination and external sorting are not specified course content.

### AP Computer Science Principles — Topic 4.3

CSN-2.A and CSN-2.B explicitly assess sequential/parallel/distributed comparisons, execution time, speedup and the limit imposed by serial work. The timing and bottleneck intuition above therefore has real assessed overlap. Implementing a multiprocessing sort or heap-based disk merge is not named scope. See the [official CED, printed pp.107–108](https://apcentral.collegeboard.org/media/pdf/ap-computer-science-principles-course-and-exam-description.pdf).

**Scope boundary:** the specialised sorting implementations are enrichment on these boards; this does not make every underlying parallel-computing idea unexamined.

## Connections

- **Prerequisite:** [[Sorting]] — the independent-halves property makes merge-based parallel and external designs possible. [[Recursion]] — fork–join *is* divide-and-conquer recursion, the recursion tree mapped onto cores. [[Big-O Notation]] — Amdahl's law is the parallel analogue of asymptotic limits: a ceiling you cannot optimise past.
- **Leads to:** [[Concurrency]] — once many workers share work, coordinating them (race conditions, mutual exclusion) becomes its own subject.
- **Relies on:** [[Heaps and Priority Queues]] — a min-heap selects the smallest current run front without loading every run into memory.
- **Cross-domain:** [[Information Theory]] — the $n\log n$ comparison lower bound from [[Sorting]] still binds *each core*, so even a perfect parallel sort can't escape the information cost of ordering; it only spreads that cost across workers.
- **Hardware:** [[Pipelining and Simultaneous Multithreading]] — the machine this algorithm runs on: multi-core, SMT, and the GPU's SIMD lanes a GPU sort exploits. Amdahl's law lives in both cards — here as the algorithm's ceiling, there as the processor's.
- **Story:** [[Stories/Dual-Core Craft]] — the serial-bottleneck idea as history. Why *StarCraft* runs its whole world on one core ("Dual-Core Craft"), how the deterministic-lockstep contract makes a real-time strategy simulation the canonical *serial* workload, and how the industry clawed parallelism back with job systems and ECS — Amdahl's law wearing a Zerg costume.
- **Application:** database `ORDER BY` on huge tables (external merge sort), the MapReduce/Spark **shuffle** (distributed sort), GPU sorting, and every multi-core library sort.
- **For 9618 / A2 students:** the concept layer beneath §15.1 (parallel processing) — read it for understanding, not for an exam answer.

---

## Beyond Syllabus

### Gustafson's law — the optimistic mirror of Amdahl
Amdahl asks "fixed problem, more cores — how much faster?" and gives a gloomy ceiling. **Gustafson's law** asks the question industry actually faces: "more cores — how much *bigger a problem* can I solve in the same time?" In practice you don't sort the same million items on a supercomputer; you sort a billion. As the problem grows, the parallel fraction $p$ grows with it (the serial setup stays roughly fixed), so the *effective* speed-up keeps climbing. Both laws are true; they answer different questions. Our benchmark shows both faces — Amdahl's ceiling at fixed $N$, and the speed-up *rising* with $N$ toward that ceiling.

### Work, span, and why the serial merge hurts
Theorists measure a parallel algorithm by two numbers: **work** $W$ (total operations $= \Theta(n\log n)$, the same as the sequential cost) and **span** $T_\infty$ (the longest chain of dependent steps — the time on *infinitely many* cores). The best possible speed-up is the **parallelism** $W / T_\infty$. Merge sort with a *sequential* merge has span $\Theta(n)$ (the final merge alone touches all $n$ elements one after another), so its parallelism is only $\Theta(\log n)$ — which is why our single-process merge capped the gain. Replace it with a **parallel merge** (split both halves at the median and merge the quarters concurrently) and the span drops to $\Theta(\log^2 n)$, unlocking far more cores. Shrinking the span is shrinking Amdahl's $1-p$.

### GPU sorting — networks, merge-path, and radix
GPUs have thousands of SIMD lanes grouped into lockstep warps that penalise data-dependent branches and scattered memory reads — so a naive two-pointer merge sort stalls badly. Real GPU sorting libraries (such as NVIDIA CUB / Thrust) match the algorithm to the key type and scale: inside registers and shared-memory tiles they use branch-free **sorting networks** like **bitonic** or **odd-even merge sort** (fixed compare-and-swap patterns, $\Theta(n\log^2 n)$ comparisons across a full network), for general comparison sorts they partition merges evenly across threads via **merge-path** binary searches in $\Theta(n\log n)$ work, and for fixed-width integers or floats they default to **parallel radix sort** ($\Theta(n)$ work in a handful of digit-bucketing passes, avoiding key comparisons altogether). The "best" sort is a joint property of algorithm and hardware.

## Python / Notation Reference

| Symbol / term | Meaning |
|---|---|
| fork–join | split work to many workers (fork), recombine results (join) |
| $p$ | fraction of runtime that can run in parallel |
| $S(c) = \dfrac{1}{(1-p)+p/c}$ | Amdahl's law — speed-up on $c$ cores |
| $S_{\max} = \dfrac{1}{1-p}$ | the ceiling as $c \to \infty$ |
| run | a sorted chunk written to disk in external sort |
| $k$-way merge | merge $k$ sorted streams at once via a heap ($\log k$ per element) |
| work $W$ | total operations ($\ge \Omega(n\log n)$ for comparison sorts) |
| span $T_\infty$ | longest dependent chain — time on infinite cores |
| GIL | CPython's Global Interpreter Lock (default builds) — serialises pure-Python bytecode across threads |
