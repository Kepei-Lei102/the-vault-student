---
chinese: 并发 (bìngfā)
aliases:
  - 并发
  - 并发编程
prerequisites:
  - "[[Operating Systems]]"
  - "[[Parallel and External Sorting]]"
  - "[[Pipelining and Simultaneous Multithreading]]"
leads_to: []
tags:
  - subject/computer-science
  - domain/concurrency
  - domain/systems-software
  - domain/software-engineering
  - level/A-Level
  - level/IB-HL
  - level/university
  - level/enrichment
  - curriculum/IB-CS
  - syllabus/IB-CS-A1-3
  - type/deep
  - type/concept
  - type/hands-on
  - notation/python
  - misconception/concurrency-equals-parallelism
  - misconception/single-line-is-atomic
  - misconception/python-threads-parallelize-cpu
  - misconception/locks-prevent-all-bugs
  - misconception/async-is-multithreaded
---

# Concurrency 并发

> *Every program you wrote in your first year ran one line after another, alone in an empty room. Nothing moved unless you moved it; if `balance` held 100 on line 4, it still held 100 on line 5. Real software does not live in an empty room. Web servers answer hundreds of users at once, phones render animations while downloading packets, and multi-core CPUs execute instructions side by side. The moment two flows of execution share data, code that is completely bug-free alone can lose money, corrupt counters, or freeze forever. This card reproduces every one of those failures in runnable Python — races, locks, deadlock, the GIL, and cooperative `asyncio` — and measures what each fix costs.*

## Definition

### Formal

**Concurrency** is the composition and execution of multiple independent tasks whose lifetimes overlap in time. Two tasks are *concurrent* whenever their execution steps may interleave — whether on a single core via rapid context switching ([[Operating Systems]]) or simultaneously across multiple cores (**parallelism**). **Parallelism** is strictly narrower: it requires multiple hardware execution units carrying out computations at the exact same instant ([[Parallel and External Sorting]]).

A program is **thread-safe** if it preserves its invariants under *every* legal interleaving of its concurrent flows. A **race condition** occurs when the observable outcome depends on the uncontrolled timing of those interleavings.

### Intuitive

A single chef cooking three dishes at once — chopping onions while the soup simmers and checking the oven while the pan heats — is **concurrent**: three tasks overlap in time, managed by one pair of hands switching at waiting points. Hiring a second chef to chop at a second board at the exact same instant adds **parallelism**. Concurrency is about *structure* (handling overlapping tasks without stepping on each other); parallelism is about *hardware throughput* (doing two things at the same instant). You can have concurrency on one core (as an OS scheduler or an `asyncio` event loop does), and you can break a program with concurrency on one core just as easily as on sixteen.

### 中文锚点

想象两位厨师共用厨房里的一块白板，上面写着今天出了多少道菜。两人都趁白板写着“10”的时候走过来扫了一眼，各自心里盘算着“待会儿改成 11”，转身炒完菜回来，先后把 10 擦掉、写上 11——明明出了两道菜，白板上却只多了一道。两位厨师单看每一步都没做错，出岔子只是因为两人的操作在同一份共享记录上交错执行了。并发要解决的核心问题就在这儿：当多个任务在时间上重叠推进、又不得不共用同一份数据或资源时，怎么保证结果不错乱。让一个人按菜谱一步步干很简单，把活分到互不干扰的灶台上也不难；真正棘手的是两只手同时伸向同一块白板的那一刻——既得约定好谁能独占白板，先把数读出来、改完再松手，又不能让两人各抓着对方要用的锅铲，干等着对方先放手。

![[concurrency-kitchen-race.webp|740]]

---

## Key Vocabulary

| English | 中文 | Meaning / gotcha |
|---|---|---|
| concurrency | 并发 | structuring overlapping tasks; works even on one core |
| parallelism | 并行 | executing multiple instructions at the exact same instant on multiple cores |
| process | 进程 | an OS-isolated running program with its own private virtual address space |
| thread | 线程 | an execution stream *inside* a process, sharing the process's heap and open files |
| coroutine | 协程 | a pausable function (`async def`) scheduled cooperatively in user space on one thread |
| race condition | 竞态条件 | bug where the result depends on accidental scheduling order across shared state |
| atomic operation | 原子操作 | an operation that completes indivisibly — no other thread can observe a half-finished state |
| critical section | 临界区 | a block of code accessing shared mutable state that at most one thread may execute at once |
| mutex (lock) | 互斥锁 | mutual-exclusion lock: ensures only one thread holds the key to a critical section |
| deadlock | 死锁 | permanent freeze where a cycle of threads each waits for a resource held by the next |
| livelock / starvation | 活锁 / 饥饿 | threads stay active without making progress (livelock), or one thread is perpetually skipped (starvation) |
| GIL | 全局解释器锁 | CPython's Global Interpreter Lock: only one thread executes Python bytecode at a time |
| event loop | 事件循环 | single-threaded dispatcher that resumes whichever `asyncio` coroutine's I/O is ready |

> [!warning] Notation & terminology trap
> **Concurrency is not parallelism**, and **multithreading is not always parallel**. In standard CPython, spawning four threads runs *concurrently* (useful for overlapping I/O waits) but *not in parallel* for pure-Python arithmetic because of the GIL. Conversely, `asyncio` gives high concurrency with *one* thread and zero OS-level thread switching.

---

## 1. Processes, threads, and coroutines — what is shared?

[[Operating Systems]] introduced the **process** as the kernel's unit of isolation: each process gets its own virtual memory map, open-file table, and security boundary. Inside a process, you can create multiple **threads**, or run hundreds of **coroutines** on a single thread's event loop. Every trade-off in concurrency follows from one question: **what do two workers share, and who decides when they switch?**

| Mechanism | Memory sharing | Who switches execution? | Switch cost | Crash isolation | Python standard tool |
|---|---|---|---|---|---|
| **Process** | Private address space (separate heap & stack; must copy/IPC) | OS kernel (preemptive timer interrupt) | High (MBs RAM, ms to spawn) | Strong — one crash stays contained | `multiprocessing` |
| **Thread** | Shared heap & globals; private call stack & registers | OS kernel (preemptive) | Medium (KBs–MBs stack, $\mu\text{s}$ switch) | Weak — one crash kills the process | `threading` |
| **Coroutine** | Shared single-threaded memory | The code itself (cooperative, only at `await`) | Tiny (hundreds of bytes, ns switch) | Weak — uncaught block freezes all | `asyncio` |

Notice the structural invariant behind that table. Processes are **safe by default** because they cannot accidentally overwrite each other's memory — you pay in spawn overhead and explicit inter-process communication (the ~70 ms startup floor measured in [[Parallel and External Sorting]]). Threads are **cheap to share** because every thread sees the exact same heap ([[Memory Allocation and the Heap]]) — which is precisely why shared-state bugs appear the moment two threads mutate the same object.

---

## 2. Race conditions — why one line of code is three instructions

Consider a single line of Python:

```python
counter = counter + 1
```

To a human reader, that looks like one indivisible step. To the CPU ([[CPU Architecture and the Fetch-Execute Cycle]]) and the Python bytecode interpreter, it is **three separate steps**:

1. **LOAD** the current value of `counter` from memory into a local register / stack slot.
2. **ADD** `1` to that local copy.
3. **STORE** the new value back to memory.

Because the OS scheduler can preempt Thread A at *any* instruction boundary ([[Interrupt Handling]]), Thread B can execute its own `LOAD → ADD → STORE` in the gap between Thread A's `LOAD` and Thread A's `STORE`. Both threads read `0`, both compute `1`, and both write `1` back: one increment silently vanishes.

![[concurrency-race-vs-mutex.svg|740]]

Watch the three machine steps interleave — and watch `threading.Lock` stop the overwrite in real time:

![[concurrency-race-vs-mutex.mp4]]

Two closely related race families account for the vast majority of real concurrency bugs:

1. **Lost update (read–modify–write):** two threads read the same old value, compute new values independently, and the later `STORE` overwrites the earlier one.
2. **Check-then-act (TOCTOU — Time of Check to Time of Use):** Thread A checks a condition (`if balance >= 100:`), gets paused before acting, and Thread B passes the exact same check and drains the account first.

### Reproducing both races and fixing them with a mutex

Every measurement on this card comes from running [`concurrency-lab.py`](concurrency-lab.py) on CPython 3.11.9 (Apple Silicon arm64). Here is the core of Experiment 1:

```python
import threading
import time

def run_bank_race(use_lock: bool) -> tuple[int, int]:
    balance = 100
    withdrawals = 0
    lock = threading.Lock()
    start_gate = threading.Barrier(8)

    def withdraw():
        nonlocal balance, withdrawals
        start_gate.wait()
        if use_lock:
            with lock:
                if balance >= 100:
                    time.sleep(0.005)
                    balance -= 100
                    withdrawals += 1
        else:
            if balance >= 100:
                time.sleep(0.005)  # simulates I/O or preemption gap
                balance -= 100
                withdrawals += 1

    threads = [threading.Thread(target=withdraw) for _ in range(8)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return withdrawals, balance

print("Unsafe:", run_bank_race(use_lock=False))
print("Safe:  ", run_bank_race(use_lock=True))
```

**Measured output (`concurrency-lab.py`):**

| Experiment | Expected | Without `Lock` | With `threading.Lock()` | Cost / note |
|---|---|---|---|---|
| **8 concurrent \$100 withdrawals from \$100** | 1 withdrawal, balance \$0 | **8 withdrawals, balance −\$700** | **1 withdrawal, balance \$0** | Check and deduct fused into one critical section |
| **4 threads × 25,000 counter increments** | 100,000 | **25,000** (75,000 lost) in 97.4 ms | **100,000** (0 lost) in 147.5 ms | Mutual exclusion cost ~1.5× wall time here |

A **mutex** (`threading.Lock`) enforces **mutual exclusion**: at most one thread can hold the lock at any moment. Any other thread calling `lock.acquire()` (entered automatically via `with lock:`) moves to the OS **blocked** state ([[Operating Systems]]) until the holder releases it — and using Python's `with lock:` guarantees release even if an exception is raised inside the block ([[File Processing and Exception Handling]]).

Look honestly at the second row's timing: locking added **50 ms** on 100,000 contested increments. A lock makes a critical section *serial*. Hold a lock over too much code — especially over slow disk or network I/O — and you erase the concurrency you came for (Amdahl's law from [[Parallel and External Sorting]]). **Keep critical sections as small as the invariant allows.**

---

## 3. Deadlock — when locks freeze the room

![[concurrency-kitchen-deadlock.webp|740]]

A single lock protects a single account. Now consider transferring money from `account_a` to `account_b`: the invariant `a.balance + b.balance = const` spans *two* accounts, so you lock both `src` and `dst`. What happens when Thread 1 calls `transfer(A, B, 10)` at the same moment Thread 2 calls `transfer(B, A, 10)`?

Thread 1 grabs Lock A and waits for Lock B. Thread 2 grabs Lock B and waits for Lock A. Neither thread will release what it holds until it gets what it is waiting for. Both sleep forever.

![[concurrency-deadlock-cycle.svg|740]]

### Coffman's four necessary conditions (1971)

A deadlock can occur **if and only if** all four of the following hold simultaneously:

1. **Mutual exclusion:** at least one resource can be held by only one thread at a time.
2. **Hold and wait:** a thread holds at least one resource while waiting to acquire another.
3. **No preemption:** a held lock cannot be forcibly stripped from a thread; only the holder can release it.
4. **Circular wait:** there exists a closed cycle of threads $T_1 \to T_2 \to \dots \to T_k \to T_1$ where each thread waits for a resource held by the next — a directed cycle in the **resource-allocation graph** ([[Graphs]]).

Because all four are *necessary*, breaking **any single condition** makes deadlock structurally impossible. In practice, mutual exclusion and no-preemption are usually required for correctness, so the cleanest general fix breaks **Circular Wait** by imposing a **global total order** on locks: if every thread always acquires locks in strictly increasing ID order ($id_1 < id_2 < \dots$), no cycle can ever form — because a cycle would require $id_1 < id_2 < \dots < id_k < id_1$, a contradiction.

```python
import threading

class Account:
    def __init__(self, aid: int, balance: int):
        self.id = aid
        self.balance = balance
        self.lock = threading.Lock()

def transfer_safe(src: Account, dst: Account, amount: int) -> None:
    first, second = (src, dst) if src.id < dst.id else (dst, src)
    with first.lock:
        with second.lock:
            src.balance -= amount
            dst.balance += amount
```

**Measured result (`concurrency-lab.py`):**
- **Opposite-order `transfer(A, B)` vs `transfer(B, A)`:** `2/2` threads timed out in deadlock.
- **Canonical lock ordering (`src.id < dst.id`):** **4,000 opposing concurrent transfers finished in 2.6 ms**, `0` deadlocks, final invariant `A.balance + B.balance = 1000 + 1000 = 2000`.

> [!tip] Two cousins of deadlock — livelock and starvation
> - **Livelock:** threads are *not* blocked; they keep changing state in response to each other without advancing — like two polite pedestrians stepping left, then right, then left in a narrow corridor. Fixing it usually means adding a small random back-off.
> - **Starvation:** a thread is perpetually passed over for a lock or CPU slot because higher-priority or luckier threads keep jumping ahead. Fair (FIFO) locks and ageing schedulers prevent it.

---

## 4. The CPython GIL — why four threads did not beat one

Now comes the surprise that trips almost every Python programmer. Suppose you split a heavy pure-Python computation into 4 equal chunks and run them across 4 threads on an 18-core machine. How much faster does it get?

**Almost none.** In standard CPython, the **Global Interpreter Lock (GIL)** is a single mutex protecting the interpreter's internal memory structures — above all, the reference counts on every Python object ([[Memory Allocation and the Heap]]). Because updating a reference count on every single object access without per-object atomic operations would corrupt memory under multithreading, CPython historically chose one coarse lock around bytecode execution: **only one thread may execute Python bytecode at any instant.**

Crucially, however, CPython **releases the GIL** whenever a thread performs blocking I/O (reading a socket, sleeping, reading disk) or enters a C/Rust extension that explicitly drops the lock (such as `numpy` array operations). That creates a stark split between **CPU-bound** and **I/O-bound** work:

![[concurrency-gil-benchmark.svg|750]]

**Measured on CPython 3.11.9 (`concurrency-lab.py`, 18 logical CPUs):**

| Workload | Sequential (1 thread) | `threading` | `multiprocessing` (4 procs) | `asyncio` (1 thread) | Why |
|---|---|---|---|---|---|
| **CPU-bound** ($4 \times 8\text{M}$ pure-Python loop) | **0.923 s** ($1.00\times$) | **0.846 s** ($1.09\times$, flat) | **0.290 s** (**$3.18\times$**) | — | GIL serialises Python bytecode across threads; separate processes have separate GILs |
| **I/O-bound** ($20 \times 100\text{ ms}$ waits) | **2.078 s** ($1.0\times$) | **0.107 s** (**$19.4\times$**) | — | — | Blocking waits release the GIL, so all 20 waits overlap |
| **High-fanout I/O** ($200 \times 100\text{ ms}$ waits) | 20.0 s (theoretical) | — | — | **0.102 s** (**$196\times$**) | Single event loop multiplexes 200 timers with no extra OS threads |
| **High-fanout I/O + 1 blocking call** (`time.sleep(0.35)`) | — | — | — | **0.456 s** (+0.35 s stall) | Synchronous block freezes the entire event loop |

> [!info] Beyond syllabus — The future of the GIL (PEP 703)
> Recall that the GIL exists mainly to keep CPython's reference counting fast and safe on one thread. Starting with **Python 3.13** (PEP 703), CPython ships an optional **free-threaded** build (`--disable-gil`) that replaces the single interpreter lock with biased reference counting and fine-grained per-object locks — trading a small single-threaded overhead for genuine multi-core Python threads. Even when the GIL is gone, though, **every race condition and deadlock rule on this card becomes *more* important, not less**, because two threads can then mutate shared Python objects at the exact same nanosecond.

---

## 5. `asyncio` — cooperative multitasking on one thread

If threads force you to guard every shared variable against unpredictable OS preemption, and processes force you to copy memory across pipes, how does a modern web server juggle 10,000 open network connections at once?

With **cooperative multitasking** via an **event loop**. In Python's `asyncio`, you mark functions that may wait on I/O with `async def` and mark every hand-off point with `await`:

```python
import asyncio
import time

async def fetch_simulated(task_id: int) -> int:
    await asyncio.sleep(0.10)  # yields control back to the event loop
    return task_id

async def main() -> None:
    t0 = time.perf_counter()
    results = await asyncio.gather(*(fetch_simulated(i) for i in range(200)))
    print(f"{len(results)} tasks finished in {time.perf_counter() - t0:.3f} s")

asyncio.run(main())
```

Two profound consequences follow directly from cooperative scheduling:

1. **Switches happen *only* at `await`.** Between two `await` expressions, your coroutine owns the single thread uninterrupted. A simple `counter += 1` with no `await` inside it cannot be preempted mid-update! *(Warning: if you put an `await` **between** reading a value and writing it back — check, `await`, act — you immediately recreate a TOCTOU race condition even on one thread!)*
2. **Never block the event loop.** Because switching is voluntary, one rogue coroutine calling a synchronous `time.sleep(0.35)` or crunching a heavy CPU loop refuses to yield — and stalls all 199 other tasks behind it (`0.102 s → 0.456 s` in our benchmark). Blocking code inside an `async` app must be offloaded with `asyncio.to_thread(...)` or a process pool.

### Choosing the right concurrency model

| What is your bottleneck? | Best Python tool | Why |
|---|---|---|
| Pure-Python CPU crunching (math, parsing, compression) | `multiprocessing` (or C/Rust extension like `numpy`) | Escapes the GIL onto separate cores |
| Blocking I/O with synchronous libraries (10–100 tasks) | `threading` (`ThreadPoolExecutor`) | Blocking I/O releases the GIL; no need to rewrite into `async` |
| Massive I/O fan-out (hundreds to 10,000+ sockets/requests) | `asyncio` | Tiny per-task memory, explicit yield points, zero thread-pool exhaustion |

> [!info] Beyond syllabus — Hardware atomics, memory models, and message passing
> Recall that a mutex puts waiting threads to sleep via the OS kernel. At the hardware level, CPUs provide **atomic read–modify–write instructions** such as **Compare-And-Swap (`CAS`)** (`atomic_compare_exchange`), which checks whether a memory word still holds `expected` and swaps in `new` in one indivisible cache-coherent bus transaction — the primitive from which locks themselves (and lock-free data structures) are built. Modern languages also attack shared-state bugs at the architecture level: **Go** popularised message passing over channels (*"Do not communicate by sharing memory; instead, share memory by communicating"*), while **Rust** encodes thread safety into its type system (`Send` and `Sync` traits) so a data race on unprotected shared mutable state refuses to compile at all.

---

## Where this is the working tool

- **Therac-25 radiotherapy machine (1985–87):** A classic safety-critical race condition (also examined in [[Program Development Life Cycle and Testing]] and [[Ethics and Ownership]]). Earlier models relied on hardware interlocks; Therac-25 replaced them with software. When a skilled operator edited treatment parameters within an 8-second window, a shared variable updated concurrently with beam positioning, delivering lethal radiation overdoses to six patients.
- **High-traffic ticketing & payment backends:** When 10,000 shoppers click "Buy" on the last concert seat in the same millisecond ([[Anatomy of a Tech Stack]], [[NoSQL and Distributed Data]]), naive `SELECT seats → if seats > 0 → UPDATE` is the exact TOCTOU withdrawal bug from §2 at scale. Databases solve it with atomic row locks, transactions (ACID isolation in [[Relational Databases]]), or atomic compare-and-update (`UPDATE seats SET qty = qty - 1 WHERE id = ? AND qty > 0`).
- **Desktop and mobile user interfaces:** Almost every GUI toolkit (iOS UIKit, Android, browser JavaScript) runs all drawing and click handling on a **single main event loop** — the exact cooperative model of `asyncio`. Running a 2-second network download or heavy loop on the UI thread freezes every button and animation (the spinning beachball) until you offload the work to a background thread or async task.

---

## Worked examples

### Example 1: Fixing a broken concurrent wallet transfer

A payment service represents each wallet with an `id`, a `balance`, and a `threading.Lock()`. Two threads simultaneously call `transfer(alice, bob, 50)` and `transfer(bob, alice, 30)` using this draft code:

```python
def broken_transfer(src, dst, amount):
    if src.balance < amount:
        return False
    with src.lock:
        with dst.lock:
            src.balance -= amount
            dst.balance += amount
            return True
```

Identify **two distinct concurrency bugs** in `broken_transfer` and rewrite it so both bugs are impossible.

*Trigger:* A shared balance is checked *before* acquiring any lock, and two locks are acquired in caller-determined order (`src` then `dst`). *Tool:* TOCTOU race analysis (§2) + Coffman's Circular Wait / canonical lock ordering (§3).

**Step 1 — Diagnose Bug 1 (TOCTOU race):** `if src.balance < amount:` executes *outside* `src.lock`. Two concurrent withdrawals from `alice` (starting with \$50) can both pass the check before either acquires `alice.lock`, driving her balance negative. **Fix:** move the balance check *inside* the locked critical section.

**Step 2 — Diagnose Bug 2 (Deadlock via Circular Wait):** `transfer(alice, bob, 50)` locks `alice` then waits for `bob`, while `transfer(bob, alice, 30)` locks `bob` then waits for `alice`. All four Coffman conditions hold. **Fix:** break Circular Wait by ordering locks by canonical wallet ID (and guard the degenerate `src is dst` case, because a non-reentrant `threading.Lock` deadlocks against *itself* if acquired twice!).

**Step 3 — Verified rewrite:**

```python
def safe_transfer(src, dst, amount):
    if src is dst:
        return True
    first, second = (src, dst) if src.id < dst.id else (dst, src)
    with first.lock:
        with second.lock:
            if src.balance < amount:
                return False
            src.balance -= amount
            dst.balance += amount
            return True
```

---

### Example 2: Choosing the right Python concurrency model

A backend engineer has three independent jobs to speed up in standard CPython 3.11 on an 8-core server:
- **Job A:** Hash 400 large password batches using a pure-Python loop.
- **Job B:** Fetch 500 JSON API endpoints over HTTPS using an `async`-capable HTTP client.
- **Job C:** Run 20 slow queries through a legacy synchronous database driver that cannot use `await`.

Choose the right concurrency tool for each job and justify the mechanism.

*Trigger:* Each job differs along two axes: **CPU-bound vs I/O-bound** and **blocking vs async-native library**. *Tool:* The CPython GIL rule (§4) + cooperative event-loop constraint (§5).

- **Job A → `multiprocessing` (`ProcessPoolExecutor`).** *Trigger:* pure-Python CPU-bound arithmetic. *Tool:* GIL serialisation. Threads stay stuck near $1\times$ because only one thread executes Python bytecode at a time; spawning up to 8 processes gives each worker its own GIL and core.
- **Job B → `asyncio` (`asyncio.gather` with bounded concurrency).** *Trigger:* high-fanout (500) network I/O with an async client. *Tool:* single-threaded cooperative event loop. All 500 network waits overlap on one thread with minimal memory overhead.
- **Job C → `threading` (`ThreadPoolExecutor`).** *Trigger:* moderate I/O fan-out (20) through a synchronous blocking driver. *Tool:* GIL release during blocking I/O. Running the synchronous driver directly inside `asyncio` would freeze the event loop; running it across 20 threads overlaps the network wait cleanly without rewriting the driver.

---

## Check your understanding

1. Can a **race condition** happen on a **single-core** CPU? Explain using instruction interleaving.
2. In Python's `asyncio`, there is only one OS thread. Does that guarantee your `async` code can never suffer from a race condition? Construct a 4-line counterexample.
3. Why does `with first.lock:` followed by `with second.lock:` (ordered by `id`) eliminate deadlock even though Mutual Exclusion, Hold and Wait, and No Preemption still hold?
4. Suppose you run `transfer_safe(a, a, 10)` (transferring from an account to *itself*) without the `if src is dst:` guard, using `threading.Lock()`. What happens, and why?

> [!success]- Check your reasoning
> 1. **Yes.** A single core still switches between threads on timer interrupts ([[Operating Systems]]). If Thread A executes `LOAD x`, gets preempted by the timer interrupt, and Thread B runs `LOAD x → ADD 1 → STORE x` before Thread A resumes `ADD 1 → STORE x`, Thread B's update is lost — zero parallelism required.
> 2. **No.** Execution switches at every `await`. If two coroutines both run `bal = await read_balance(); if bal >= 100: await write_balance(bal - 100)`, Coroutine 1 yields during `read_balance` / `write_balance` and Coroutine 2 reads the same stale `bal` — a classic TOCTOU race on a single thread.
> 3. **Coffman's four conditions are jointly necessary.** Ordering locks by strict ID order makes a directed wait cycle ($id_1 < id_2 < \dots < id_k < id_1$) mathematically impossible, breaking Circular Wait — so deadlock cannot form even while the other three conditions remain true.
> 4. **Self-deadlock.** `threading.Lock()` is *non-reentrant*: the thread acquires `a.lock` as `first`, then tries to acquire `a.lock` again as `second`, and blocks forever waiting for *itself* to release the lock. (Using an explicit `if src is dst:` guard — or a reentrant `threading.RLock()` where justified — avoids it.)

---

## Common Misconceptions

### 1. "Concurrency and parallelism mean the same thing."

They do not. Concurrency is managing multiple overlapping tasks (possible on a single core via OS scheduling or `asyncio`); parallelism is executing multiple computations at the exact same instant across multiple cores. You can have concurrency bugs on a 1-core machine, and you can have a parallel map-reduce job with zero shared-state races.

### 2. "A single line like `x += 1` is atomic."

Source-code lines are not machine instructions. `x += 1` compiles to load, add, and store — three distinct operations that the scheduler can split apart. Never trust source-line brevity as thread safety; either protect shared mutations with a lock/atomic primitive or avoid sharing mutable state altogether.

### 3. "Spinning up 8 Python threads will make my CPU loop 8× faster."

In standard GIL-enabled CPython, pure-Python threads take turns holding one Global Interpreter Lock, so CPU-bound loops stay around $1\times$ (and can even run slightly slower from lock contention). Use `multiprocessing` (or GIL-releasing C/Rust extensions such as `numpy`) for CPU-bound work; save `threading` for blocking I/O.

### 4. "Once I add locks, my concurrent code is safe."

Locks fix races on the data they guard, but introduce **new failure modes**: acquiring multiple locks in inconsistent orders creates **deadlock**, holding locks across slow I/O destroys throughput, and forgetting to include the *check* inside the lock leaves a TOCTOU race wide open.

### 5. "`asyncio` uses hidden background threads to run coroutines in parallel."

No — an `asyncio` event loop runs all your coroutines on **one single thread**, switching only at explicit `await` points. That is why a single blocking `time.sleep()` or heavy CPU loop inside one coroutine freezes every other task on the loop.

---

## Exam Notes

### IB Computer Science (2027 guide — SL & HL)

- **A1.3.5 (HL only):** explicitly requires explaining *"the role of the operating system in managing multitasking and resource allocation — including task scheduling, resource contention and deadlock."* Know **Coffman's four deadlock conditions**, how a resource-allocation cycle forms, and how lock ordering breaks Circular Wait.
- **B2.3.1 (SL & HL):** names avoiding **deadlock** alongside infinite loops as a core program-correctness goal.
- **A3.1.1 & A3.4 (HL):** name **concurrency control** as a key feature of relational and distributed databases (see [[Relational Databases]] and [[NoSQL and Distributed Data]]).
- The IB guide even lists comparing **multithreading vs asynchronous programming** on CPU-bound vs I/O-bound workloads as a model Extended Essay investigation — directly mirroring §4–§5 above.

### Cambridge International A-Level 9618 (2027–29)

- **Boundary only:** 9618 examines hardware parallel processing architectures (§15.1 — SISD/SIMD/MISD/MIMD, covered in [[Pipelining and Simultaneous Multithreading]] and [[Parallel and External Sorting]]) and OS process states & scheduling (§16.1 — covered in [[Operating Systems]]). It does **not** examine threads, mutexes, race conditions, Coffman's deadlock conditions, the GIL, or `asyncio`.

### Where it is *not* examined

- **Cambridge IGCSE 0478 (2026–28):** Not examined (OS multitasking appears only at a high level under §4.1 in [[Operating Systems]]).
- **Cambridge A-Level 9618 (2027–29):** Threads, race conditions, mutexes, deadlocks, the GIL, and `asyncio` are enrichment beyond the syllabus.
- **AP Computer Science A (Fall 2025 CED):** Not examined (the CED's only concurrency-named exception is single-threaded `ConcurrentModificationException` during `ArrayList` traversal, covered in [[Java Arrays and ArrayList]]).

---

## Connections

- **Builds on:** [[Operating Systems]] — process states (running/ready/blocked) and preemptive timer scheduling; [[Pipelining and Simultaneous Multithreading]] — hardware threads and multi-core execution; [[Parallel and External Sorting]] — fork–join parallelism, Amdahl's law, and the CPython `multiprocessing` crossover.
- **Related mechanisms:** [[Interrupt Handling]] — the timer interrupt that creates preemptive interleavings; [[Memory Allocation and the Heap]] — the shared process heap and CPython reference counting behind the GIL; [[Graphs]] — cycle detection in the resource-allocation graph behind deadlock; [[Flip-Flops]] — race conditions down at the logic-gate picosecond level ($S=R=1$).
- **Real-world & distributed extensions:** [[Anatomy of a Tech Stack]] — handling concurrent HTTP requests and shared state in a live server; [[Relational Databases]] & [[NoSQL and Distributed Data]] — ACID isolation, row locking, and distributed concurrency control; [[Program Development Life Cycle and Testing]] & [[Ethics and Ownership]] — the Therac-25 race-condition tragedy.
- **Story companion:** [[Dual-Core Craft]] — why the end of free single-core clock scaling forced software into the multicore concurrency era.

---

## LaTeX Reference

| Symbol | LaTeX | Notes |
|---|---|---|
| $T_1 \to T_2$ | `T_1 \to T_2` | Wait-for edge in a resource-allocation graph |
| $\mu\text{s}$ | `\mu\text{s}` | Microsecond ($10^{-6}\text{ s}$) |
| $19.4\times$ | `19.4\times` | Measured speedup factor |
