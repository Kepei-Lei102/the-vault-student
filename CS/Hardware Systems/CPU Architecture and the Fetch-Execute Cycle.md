---
chinese: 处理器架构与取指执行周期 (chǔlǐqì jiàgòu yǔ qǔzhǐ zhíxíng zhōuqī)
aliases:
  - Arithmetic Logic Unit
  - 处理器架构与取指执行周期
prerequisites:
  - "[[Logic Gates]]"
  - "[[Number Bases]]"
  - "[[Von Neumann machine]]"
  - "[[Half-Adder and Full-Adder]]"
leads_to:
  - "[[The Modern CPU vs the Textbook Model]]"
  - "[[Pipelining and Simultaneous Multithreading]]"
  - "[[Assembly Language]]"
  - "[[RAM and the Memory Hierarchy]]"
  - "[[Clock Domains and Metastability]]"
  - "[[Input and Output Devices]]"
  - "[[Embedded Systems]]"
  - "[[Interrupt Handling]]"
  - "[[Operating Systems]]"
tags:
  - subject/computer-science
  - domain/computer-architecture
  - level/IGCSE
  - level/A-Level
  - curriculum/Cambridge-0478
  - curriculum/Cambridge-9618
  - curriculum/IB-CS
  - syllabus/0478-3-1
  - syllabus/9618-4-1
  - syllabus/IB-CS-A1-1
  - type/deep
  - misconception/pc-holds-the-instruction
  - misconception/cpu-runs-high-level-code
  - misconception/von-neumann-is-a-component
  - misconception/mar-mdr-confusion
---

# CPU Architecture and the Fetch-Execute Cycle 处理器架构与取指执行周期

> *A CPU does exactly one thing, a few billion times a second: it fetches the next instruction from memory, works out what it means, and carries it out. Everything else — every app, every game, every model — is that one loop, repeated. Inside are the registers that hold the work in progress, the buses that move it, and the **stored-program** idea that lets a machine be reprogrammed instead of rewired.*

## Definition — the stored-program machine

A **CPU** (central processing unit, 中央处理器) is the component that executes instructions. Almost every computer ever built follows the **von Neumann architecture**: a single main memory holds **both the program and the data**, and the CPU repeatedly **fetches**, **decodes**, and **executes** instructions from it. The CPU has four kinds of part:

- **Control Unit (CU, 控制单元)** — the conductor; it fetches and decodes each instruction and sends the control signals that make everything else happen.
- **Arithmetic Logic Unit (ALU, 算术逻辑单元)** — does the actual arithmetic and logic (built from [[Logic Gates]] — an adder is just gates).
- **Registers (寄存器)** — a handful of tiny, ultra-fast storage cells *inside* the CPU that hold the instruction and data currently being worked on.
- **Buses (总线)** — the wires that carry addresses, data, and control signals between the CPU and memory.

The deep idea — **the program is just data in memory** — is what makes a computer *general-purpose*: to make it do something new you load a different program, you don't rewire it. That is the physical embodiment of Turing's 1936 *universal machine* (→ [[Turing Machine]]), given a buildable architecture by von Neumann in 1945 (→ [[Von Neumann machine]]).

### 中文锚点

同一台电脑，刚才还在跑游戏，打开另一个程序，就开始修照片了。你没有拆开机箱换零件，变的是它从内存里读到的指令。就像同一间厨房换一份菜谱，原来的锅灶就能做出另一道菜；处理器不断取来一条指令，认出该做哪种操作，再把它执行掉。它并不懂“我要修得好看一点”，只能照着程序规定的步骤做。电脑能换着干活，靠的是把做事的步骤也存进机器里，让同一套硬件反复读取。

---

> [!tip] Reading signpost · 阶段停靠路标
> - **IGCSE (`0478` §3.1) & IB CS SL (`A1.1.1`, `A1.1.5`):** Focus on the **stored-program concept**, **CU / ALU**, the **three buses**, the **five core registers (`PC`, `MAR`, `MDR`, `CIR`/`IR`, `ACC`/`AC`)**, **ports**, **clock/cores/cache**, and **Worked Example 1** (`IX` and `Status register` are AS/A-Level extensions).
> - **AS / A-Level (`9618` §4.1) & IB CS HL (`A1.1.6`):** Add **general-purpose vs special-purpose registers**, **`IX` and `Status register`**, **Immediate Access Store (`IAS`)**, and **Worked Example 2** on bus-width addressing ($2^n$) and branch (`JMP`) control flow. (`AP Computer Science A` does not examine CPU architecture.)

## The von Neumann model — components and buses

![[vonneumann-cpu.svg|720]]

A **microprocessor** is a CPU implemented on a single integrated circuit. Main memory is also called the **immediate access store (IAS)**: it holds the instructions and data currently available to the processor, unlike backing storage such as an SSD. “Immediate” distinguishes direct access by the processor from loading a file; it does not mean zero delay.

The CPU and main memory (RAM) are separate; they talk over three **buses**:

| Bus | Direction | Carries | Width matters because… |
|-----|-----------|---------|------------------------|
| **Address bus** (地址总线) | one-way (CPU → memory) | the address to read/write | $n$ lines address $2^n$ locations — a 32-bit address bus reaches 4 GiB **if each location holds one byte** |
| **Data bus** (数据总线) | two-way (bidirectional) | the data or instruction itself | wider bus = more bits moved per transfer (often = the word size) |
| **Control bus** (控制总线) | two-way | control signals (read/write, clock tick, interrupt) | coordinates *when* and *which way* data moves |

The single shared path between CPU and memory is the architecture's one weakness — the **von Neumann bottleneck** (see Beyond Syllabus).

## The registers — where the work in progress lives

Registers are the fastest storage in the machine — faster than cache, far faster than RAM — because they sit *inside* the CPU. The named registers have distinct jobs:

| Register | Name | Holds |
|----------|------|-------|
| **PC** | Program Counter (程序计数器) | the **address of the *next* instruction** — *not* the instruction |
| **MAR** | Memory Address Register (存储器地址寄存器) | the address currently being read from / written to |
| **MDR** | Memory Data Register (存储器数据寄存器) | the data or instruction just read from (or about to be written to) memory |
| **CIR** | Current Instruction Register (当前指令寄存器) | the instruction currently being decoded and executed |
| **ACC** | Accumulator (累加器) | the working value — the result of the latest ALU operation |
| **IX** | Index Register (变址寄存器) | an offset added to a base address to walk through array elements — see [[Assembly Language]] |
| **Status register** | flags (状态寄存器) | condition flags — carry, zero, negative, **overflow** (→ [[Overflow and Underflow]]) |

**General-purpose registers** can hold a range of operands and intermediate results. **Special-purpose registers** have architectural jobs: PC selects the next instruction, MAR addresses memory, and CIR holds the current instruction. An accumulator is a working register with a designated arithmetic role in this teaching architecture; register names and restrictions vary between processors.

> **The single most common mistake:** the **PC holds an *address*, the CIR holds the *instruction*.** The PC is a bookmark ("read next from here"); the CIR is the page you're currently reading. And **MAR vs MDR**: the MAR is the *address* (which mailbox), the MDR is the *contents* (what's in it).

## The fetch–decode–execute cycle, register by register

This is the loop. Follow the data moving between registers — that register-transfer view is exactly what the exam wants.

**Fetch** — *get the next instruction:*
1. `PC → MAR` — copy the next-instruction address from the PC into the MAR.
2. The CU asserts **read** on the control bus; memory puts the contents of `memory[MAR]` on the data bus → `→ MDR`.
3. `MDR → CIR` — move the fetched instruction into the Current Instruction Register.
4. `PC → PC + 1` — increment the PC so it points at the instruction *after* this one.

**Decode** — *work out what it means:*
5. The CU splits the instruction in the CIR into an **opcode** (what operation) and an **operand** (what to operate on — usually a memory address or a value).

**Execute** — *do it.* The exact steps depend on the opcode. Three canonical cases:
- **`LOAD x`** — operand `x → MAR`; read; `memory[x] → MDR → ACC`.
- **`ADD x`** — operand `x → MAR`; read; `memory[x] → MDR`; the **ALU** adds MDR to ACC; result `→ ACC` (status flags updated).
- **`STORE x`** — `ACC → MDR`; operand `x → MAR`; the CU asserts **write**; `MDR → memory[x]`.

Then the cycle repeats from the (now incremented) PC — billions of times a second.

> **Jumps are where the PC earns its name.** A branch instruction like `JMP x` simply does `operand x → PC`: the next fetch reads from `x` instead of the next-in-line address. That one move is the entire basis of loops, `if`, and function calls — and it is exactly the *control hazard* the [[Pipelining and Simultaneous Multithreading|pipeline]] has to predict, because the CPU wants to fetch the next instruction *before* it knows where the jump leads.

## Ports — connecting the processor's world to yours

A **port** connects a peripheral to the computer. Its connector shape and its signalling rules are different things: a plug fitting does not establish every capability.

| Port | What it carries | Typical use and limitation |
|---|---|---|
| **USB** | digital data and, where supported, electrical power | keyboards, storage, cameras and charging; speed and power depend on the USB version, cable and devices |
| **HDMI** | digital video and audio | a laptop connected to a monitor, television or projector; one connection can carry picture and sound |
| **VGA** | analogue video | an older monitor or projector; audio needs a separate connection |

A classroom laptop can show a film through VGA while the room stays silent: the video connection carries **no audio**. Converting digital HDMI output to analogue VGA also requires signal conversion, not merely a differently shaped plug.

## Clock speed, cores, and cache (briefly)

Three numbers on every spec sheet, all about how fast and how parallel this cycle runs:

- **Clock speed** (时钟频率) — how many cycles per second. 3 GHz ≈ three billion ticks per second; each fetch/decode/execute step is paced by the clock.
- **Cores** (核心) — a core is *one* complete fetch-execute engine. A quad-core CPU has four, running four instruction streams at once.
- **Cache** (高速缓存) — small, fast memory between the CPU and RAM that keeps recently-used instructions/data close, so the CPU waits on the slow main memory less often.

*Raising the clock, adding cores, and the deep tricks that keep one core busy (pipelining, out-of-order, SMT) are the whole story of [[Pipelining and Simultaneous Multithreading]] — the sequential FDE loop here is the baseline model those tricks accelerate.*

## Instruction sets and machine code

The CU can only decode instructions from a fixed repertoire — the CPU's **instruction set**. Each **machine-code** instruction is just **binary** (→ [[Number Bases]]): a few bits of **opcode** followed by an **operand**.

```text
  opcode    operand
 ┌──────┬──────────────┐
 │ 0010 │ 0000 1101 01 │   e.g. "LOAD the value at address 53"
 └──────┴──────────────┘
```

Humans write **assembly** (`LOAD 53`) — a one-to-one readable form of machine code — and an *assembler* turns it into the binary the CU executes. High-level languages (Python, Java) are translated, in many steps, down to this same machine code: **the CPU never runs your source code; it only ever runs machine code** (see [[Assembly Language]] for symbolic addressing and instruction groups).

## Worked Examples

### Example 1 — Trace a 3-instruction program (`C = A + B`)

A program in memory computes `C = A + B`. Addresses 0–2 hold the instructions; A=`5` at address 50, B=`3` at 51, C at 52.

*Trigger:* Register-by-register trace of sequential machine instructions stored in RAM alongside their data operands. *Tool:* Separate **Fetch** (`PC → MAR`, read `memory[MAR] → MDR → CIR`, `PC → PC + 1`) from **Execute** (load operand address into `MAR`, transfer data via `MDR`, route arithmetic through `ALU → ACC`, or assert write on `STORE`).

| Addr | Instruction |
|------|-------------|
| 0 | `LOAD 50` |
| 1 | `ADD 51` |
| 2 | `STORE 52` |

Tracing the registers (PC starts at 0):

| Step | Action | PC | MAR | MDR | CIR | ACC |
|------|--------|----|----|----|----|----|
| Fetch | `PC→MAR`, read, `→MDR→CIR`, `PC+1` | 1 | 0 | `LOAD 50` | `LOAD 50` | — |
| Exec | `50→MAR`, read `memory[50]→MDR→ACC` | 1 | 50 | 5 | `LOAD 50` | **5** |
| Fetch | next instruction | 2 | 1 | `ADD 51` | `ADD 51` | 5 |
| Exec | `51→MAR`, read `3→MDR`, ALU `5+3` | 2 | 51 | 3 | `ADD 51` | **8** |
| Fetch | next instruction | 3 | 2 | `STORE 52` | `STORE 52` | 8 |
| Exec | `ACC→MDR`, `52→MAR`, write | 3 | 52 | 8 | `STORE 52` | 8 |

After three cycles, `memory[52] = 8`. That is a CPU computing `5 + 3` — and *every* program is this, scaled up.

#### The same trace, animated

Watch the registers fill and the values ride the buses through all three instructions, with the phase (FETCH / DECODE / EXECUTE) called out at each step. Pause on any micro-step:

![[fde-cycle.mp4]]

### Example 2 — Address-bus upgrade and a branch (`JMP`) overwrite

A microcontroller has a **16-bit address bus** and a **16-bit data bus**, with byte-addressable memory (`1 byte` per address).
(a) How much memory (in KiB) can it address directly, and what happens to that maximum if the address bus is widened to **20 lines**?
(b) At address `12`, the CPU fetches `JMP 40`. State the value in `PC` at the end of **Fetch** and at the end of **Execute**.

*Trigger:* Part (a) links bus width to maximum addressable memory; part (b) traces a control-flow instruction rather than a data transfer. *Tool:* (a) Only the **address bus** width $n$ sets the location count $2^n$ (the data bus width sets transfer size per cycle, not location count); (b) Fetch always increments `PC` blindly (`12 → 13`) before Decode knows the instruction is a jump, and Execute then overwrites `PC` with the jump target.

- **(a)** With $16$ address lines, the CPU addresses $2^{16} = 65\,536\text{ bytes} = 64\text{ KiB}$. Widening to $20$ lines adds $4$ binary bits, multiplying addressable locations by $2^4 = 16$ to give $2^{20}\text{ bytes} = 1\,024\text{ KiB} = 1\text{ MiB}$ (not $+4\text{ KiB}$).
- **(b)** End of **Fetch**: `MAR = 12`, `CIR = JMP 40`, and **`PC = 13`** (auto-incremented before decoding). End of **Execute**: the CU copies the operand into the program counter, so **`PC = 40`** — the next Fetch reads from address `40` instead of `13`.

## Check your understanding

1. During the execution of `ADD 51` (located at address `1`), `MAR` takes two different values across the full FDE cycle. What are those two values, and why does `MAR` change mid-cycle?
   > [!success]- Check your reasoning
   > During **Fetch**, `MAR = 1` (copied from `PC`) to read the instruction `ADD 51` itself from memory. During **Execute**, `MAR = 51` (the operand from `CIR`) to read the data value stored at address `51` so the ALU can add it to `ACC`. Both code and data live in the same von Neumann memory, so both travel via `MAR`/`MDR`.

2. A classmate says: *"Widening the data bus from 16 bits to 32 bits doubles the maximum RAM the CPU can address."* Why is that wrong, and what *does* doubling the data bus change?
   > [!success]- Check your reasoning
   > Maximum addressable locations depend on the **address bus** ($2^n$ addresses for $n$ address lines), not the data bus. Widening the **data bus** from 16 to 32 bits doubles how many bits can travel between CPU and RAM in a single bus transfer, reducing the number of memory fetches needed for 32-bit words, without changing how many addresses exist.

3. Why can connecting a laptop's HDMI port to an older VGA projector with a passive wire-only plug adapter fail in two separate ways (both picture and sound)?
   > [!success]- Check your reasoning
   > First, **HDMI is digital** whereas **VGA is analogue**, so displaying the picture requires active digital-to-analogue signal conversion, not just remapping pins. Second, **VGA carries video only**, so audio will not reach the projector unless routed over a separate audio connection.

## Common Misconceptions

- **"The PC holds the next instruction."** No — it holds its **address**. The instruction itself lands in the **CIR**. (PC = bookmark; CIR = the page.)
- **"MAR and MDR are interchangeable."** No — **MAR = address** (which location), **MDR = data** (its contents). Read/write always loads the MAR first.
- **"The CPU runs my Python / Java directly."** No — it executes only **machine code**; translators (compilers/interpreters/assemblers) convert high-level code down to it.
- **"Von Neumann is a part of the CPU."** No — it's the **architecture** (stored-program; one memory for code + data), not a component. Its rival is the **Harvard** architecture (separate code/data memories).
- **"A higher clock speed always means a faster computer."** Not necessarily — performance is clock × **IPC** × cores, and IPC depends on all the tricks in [[Pipelining and Simultaneous Multithreading]].

## Exam Notes

### Cambridge 0478 (IGCSE), §3.1 Computer architecture

1(a) "Understand the role of the central processing unit (CPU) in a computer"; 1(b) "Understand what is meant by a microprocessor" ("a type of integrated circuit on a single chip"). 2(a) "Understand the purpose of the components in a CPU, in a computer that has a Von Neumann architecture", the notes listing "units: arithmetic logic unit (ALU) and control unit (CU)", "registers: program counter (PC), memory address register (MAR), memory data register (MDR), current instruction register (CIR) and accumulator (ACC)", and "buses: address bus, data bus and control bus". 2(b) "Describe the process of the fetch–decode–execute (FDE) cycle, including the role of each component in the process": fetched from RAM, stored in specific registers, transmitted on the buses. 3: "core, cache and clock" and how they affect performance. 4: the instruction set as "a list of all the commands that can be processed by a CPU", in machine code. Embedded systems are point 5 ([[Embedded Systems]]).

### Cambridge 9618 (AS Level), §4.1 Central Processing Unit (CPU) Architecture

"Show understanding of the basic Von Neumann model for a computer system and the stored program concept"; "the purpose and role of registers, including the difference between general purpose and special purpose registers", the special-purpose list being PC, MDR, MAR, ACC, Index Register (IX), CIR and the Status Register; "the purpose and roles of the Arithmetic and Logic Unit (ALU), Control Unit (CU) and system clock, Immediate Access Store (IAS)"; data transfer "using the address bus, data bus and control bus"; and the performance factors "processor type and number of cores, the bus width, clock speed, cache memory". Assembly and addressing modes are §4.2 ([[Assembly Language]]).

### IB Computer Science (2027 guide), A1.1

A1.1.1 "Describe the functions and interactions of the main CPU components": "Units: arithmetic logic unit (ALU), control unit (CU)"; "Registers: instruction register (IR), program counter (PC), memory address register (MAR), memory data register (MDR), accumulator (AC)"; "Buses: address, data, control"; "Processors: single core processor, multi-core processor, co-processors"; and "a diagrammatic representation of the relationship between the specified CPU components". A1.1.5 "Describe the fetch, decode and execute cycle": "the basic operations a CPU performs to execute a single instruction in machine language" and "the interaction between memory and registers via the three buses". Note the IB names: IR for CIR, AC for ACC. Pipelining in multi-core architectures is A1.1.6, HL only ([[Pipelining and Simultaneous Multithreading]]).

### Where this is *not* examined, and what is unverified

AP Computer Science A has no hardware architecture. The AP Computer Science Principles course description is not on file, so its high-level treatment of the fetch–execute idea, stated in an earlier version, is not verified here.

## Connections

- **Prerequisite:** [[Logic Gates]] — the ALU and the registers are built from gates; an adder *is* gates. [[Number Bases]] — machine-code instructions and addresses are binary.
- **The modern realisation:** [[Pipelining and Simultaneous Multithreading]] — the same fetch-execute cycle, accelerated (overlapped, reordered, run on many units and cores). The basic model explains each instruction; pipelining explains how their execution overlaps.
- **The ancestors:** [[Turing Machine]] — the 1936 *theoretical* universal machine (what is computable); [[Von Neumann machine]] — the 1945 *architectural* ancestor (the stored-program idea behind this model). The lineage Turing → von Neumann → the FDE CPU.
- **Extends to:** [[Assembly Language]] — the human-readable form of the machine code the CU decodes (9618 §4.2). [[The Modern CPU vs the Textbook Model]] — how far a real core has grown past this 5-register picture.
- **Uses:** [[Overflow and Underflow]] — the status-register carry/overflow flags are set by the ALU here.
- **History:** [[Stories/The Boolean-to-Silicon Bridge]] — Turing's universal machine, von Neumann's 1945 EDVAC report, and the road to silicon; [[You Never Expect the Change of Needs]] — what doubling the register file quietly bought when x86 went 64-bit: fewer trips to memory, and a gift gamers could feel.

## Beyond Syllabus

### The von Neumann bottleneck
Because instructions *and* data share one memory and (classically) one bus, the CPU often sits idle waiting for memory — the **von Neumann bottleneck**. As CPUs outran memory speed, this became the dominant performance problem (the *memory wall* in [[Pipelining and Simultaneous Multithreading]]). The whole cache hierarchy exists to soften it.

### Harvard architecture — the rival
A **Harvard architecture** keeps instructions and data in *separate* memories with *separate* buses, so the CPU can fetch an instruction and a data word at the same time. Pure Harvard is rare for general computers, but a **modified Harvard** lives inside almost every modern chip: the **L1 cache is split** into separate instruction and data caches (recall the `L1-I` in the [[Pipelining and Simultaneous Multithreading|pipeline diagrams]]) sitting on top of one unified main memory. Microcontrollers and DSPs often go full Harvard.

### Microcode — a CPU inside the CPU
On complex (CISC) chips, one machine instruction may itself be carried out by a tiny built-in program of **microcode** — the control unit running its own even-lower-level steps. It is the seam where [[Pipelining and Simultaneous Multithreading|x86's complex instructions get cracked into RISC-like micro-ops]], and a preview of the [[CISC vs RISC]] story.

### The lineage, in one line
**Turing (1936)** proved one *universal* machine could compute anything computable, given the right description on its tape. **von Neumann (1945)** made that description *live in the same memory as the data* — the stored-program computer. Every fetch-execute cycle you traced above is that 80-year-old idea, ticking. (→ [[Turing Machine]], [[Von Neumann machine]].)

## LaTeX / Notation Reference

| Symbol | Meaning |
|--------|---------|
| PC | Program Counter — address of the next instruction |
| MAR | Memory Address Register — address being accessed |
| MDR | Memory Data Register — data/instruction in transit (also MBR) |
| CIR | Current Instruction Register — instruction being executed |
| ACC | Accumulator — working value / ALU result |
| CU / ALU | Control Unit / Arithmetic Logic Unit |
| $2^n$ | locations addressable by an $n$-line address bus |
