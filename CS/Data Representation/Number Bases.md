---
chinese: 进制 (jìnzhì)
aliases:
  - 进制
prerequisites:
  - "[[Laws of Indices]]"
leads_to:
  - "[[Logic Gates]]"
  - "[[Two's Complement]]"
  - "[[Half-Adder and Full-Adder]]"
  - "[[CPU Architecture and the Fetch-Execute Cycle]]"
  - "[[Floating-Point Representation]]"
  - "[[Text Encoding]]"
  - "[[Storage Units (Vocab)]]"
  - "[[Image Encoding]]"
  - "[[Sound Encoding]]"
  - "[[Assembly Language]]"
  - "[[Bitwise Operations]]"
  - "[[Gray Code]]"
  - "[[Error Detection and Correction]]"
tags:
  - subject/computer-science
  - subject/mathematics
  - domain/data-representation
  - level/IGCSE
  - level/A-Level
  - curriculum/Cambridge-0478
  - curriculum/Cambridge-9618
  - curriculum/IB-CS
  - syllabus/IB-CS-A1-2
  - syllabus/0478-1-1
  - syllabus/9618-1-1
  - type/deep
  - type/definition
  - notation/binary
  - notation/hexadecimal
  - misconception/binary-is-a-different-number
  - misconception/leading-zeros-change-value
  - misconception/hex-is-its-own-number-system
  - misconception/base-subscript-dropped
---

# Number Bases — Binary and Hexadecimal 进制

## Definition

A **number base** (or *radix*) is the size of the "alphabet of digits" a counting system uses, and the number whose powers give each column its weight. We grow up in **denary** (base 10, digits 0–9). Computers run on **binary** (base 2, digits 0 and 1), and programmers read binary through **hexadecimal** (base 16, digits 0–9 then A–F).

The crucial thing to hold onto from the start: **changing base does not change the number.** Eleven sheep are eleven sheep whether you write them `11` (denary), `1011` (binary), or `B` (hex). A base is a *notation* — a way of spelling a quantity — not a different quantity. Every base works by the *same* rule, **place value**, just with a different column weight.

Computers use base 2 for one physical reason: a circuit element is reliably either **off or on** (low or high voltage) — two states, cleanly distinguishable, exactly the [[Logic Gates|gates]] that make up every chip. There is no cheap, reliable "ten-state" wire, so hardware counts in two. Hex exists because raw binary is exhausting for humans to read, and base 16 packs neatly into binary (one hex digit = four bits).

### 中文锚点

90 分钟和 1 小时 30 分是同一段时间，只是改成了每 60 个一捆；13 个鸡蛋和"一打零一个"是同一堆鸡蛋，只是改成了每 12 个一捆。进制就是这么回事：约定好每多少个捆成一捆。我们有十根手指，所以习惯十个一捆，"二十三"就是两捆十个再加三个零头。计算机的电路只有"关"和"开"两种稳定状态，只好两个一捆，同样这么多，写成二进制就是 10111：一个十六、零个八、一个四、一个二、一个一。数量从头到尾没变，变的只是捆法。十六进制是十六个一捆，是为了方便人读二进制：一个十六进制位正好对应四个二进制位。

### 术语对照 (Terms)

**进制**（jìnzhì, number base / radix）：一个计数系统用多少个数字符号，以及每一位的「权重」是哪个数的幂。

- **十进制**（shí jìnzhì, denary, base 10）：人类日常用，数字 0–9。
- **二进制**（èr jìnzhì, binary, base 2）：计算机用，只有 0 和 1。原因很物理 —— 电路只有**关/开**（低/高电压）两个稳定状态，正是 [[Logic Gates|逻辑门]]。没有便宜可靠的「十种状态」的元件，所以硬件用二进制。
- **十六进制**（shíliù jìnzhì, hexadecimal, base 16）：程序员用来**读**二进制，数字 0–9 再加 A–F。一个十六进制位 = 四个二进制位（一个 **nibble** 半字节），所以一字节（8 位）= 两个十六进制位。

最关键的一句：**换进制不改变数本身。** 11（十进制）、1011（二进制）、B（十六进制）是同一个数的三种写法。所有进制都用同一条规则——**位值**（place value）——只是每位的权重不同。

## Place value — the one idea behind every base

In any base $b$, a string of digits is shorthand for a sum of **digit × power of $b$**. The rightmost column is $b^0 = 1$, the next is $b^1$, then $b^2$, and so on. Denary `214` means

$$2\times10^2 + 1\times10^1 + 4\times10^0 = 200 + 10 + 4.$$

Binary is the identical idea with $b=2$, so the column weights are the powers of two — $1, 2, 4, 8, 16, 32, 64, 128, \dots$ — and the only digits are 0 and 1 (each column is simply *present* or *absent*):

$$1101\,0110_2 = 128 + 64 + 16 + 4 + 2 = 214.$$

That's the whole engine. Learn the powers of two up to 256 by heart (they're the binary "times table") and conversions become reading off a checklist.

![[number-bases-byte.svg|697]]
*One byte, three ways. Each of the 8 bits is worth a power of two (top row); add the columns where the bit is 1 to get the denary value (214). Split the byte into two 4-bit **nibbles** and each becomes a single hex digit — `1101` = D, `0110` = 6 — so the same byte is `0xD6`. Binary for the machine, hex for the human, denary for everyday life; one quantity throughout.*

## Binary (base 2)

A single binary digit is a **bit**. Eight bits make a **byte**; four bits (half a byte) is a **nibble**. An 8-bit byte holds $2^8 = 256$ different patterns, i.e. the values 0–255.

**Binary → denary.** Add the place values where the bit is 1. For `1001101`:
$$1001101_2 = 64 + 8 + 4 + 1 = 77.$$

**Denary → binary, method 1 (subtract powers).** Take the largest power of two that fits, subtract, repeat. For 77: $64$ fits (remainder 13), $8$ fits (rem 5), $4$ fits (rem 1), $1$ fits (rem 0) → columns 64, 8, 4, 1 are on → `1001101`.

**Denary → binary, method 2 (repeated division by 2).** Divide by 2, write the remainder, repeat with the quotient; read the remainders **bottom-up**:

| ÷2 | quotient | remainder |
|---|---|---|
| 77 | 38 | **1** |
| 38 | 19 | **0** |
| 19 | 9 | **1** |
| 9 | 4 | **1** |
| 4 | 2 | **0** |
| 2 | 1 | **0** |
| 1 | 0 | **1** |

Reading the remainders from bottom to top: `1001101` — the same answer. (Method 2 is the one that generalises to *any* base: repeatedly divide by the base, read the remainders backwards.)

Written as a full byte, 77 is `0100 1101` — the **leading zero** pads it to 8 bits but changes nothing, exactly as `077` is still 77 in denary.

## Hexadecimal (base 16)

Base 16 needs sixteen digits, so after 0–9 it borrows letters: A = 10, B = 11, C = 12, D = 13, E = 14, F = 15. Column weights are powers of 16: $1, 16, 256, \dots$

The reason hex earns its place is its exact fit with binary: **$16 = 2^4$, so one hex digit is precisely one nibble (4 bits), and one byte is precisely two hex digits.** That makes binary↔hex conversion a no-arithmetic operation — you just chunk the bits into fours.

**Binary → hex.** Group the bits into nibbles from the right and translate each:
$$\underbrace{1101}_{\text{D}}\ \underbrace{0110}_{6} \;=\; \text{0xD6}.$$

**Hex → binary.** Expand each hex digit to its 4-bit pattern: `0x2F` → `0010 1111`.

**Hex → denary.** Weight by powers of 16: `0xD6` $= 13\times16 + 6 = 208 + 6 = 214$.

**Denary → hex.** Repeated division by 16: $214 = 13\times16 + 6$ → digit 6, then 13 = D → `0xD6`.

A note on **notation**: the same digits mean different values in different bases, so the base must be made clear. Conventions you'll meet: a subscript (`1101_2`, `D6_{16}`), a `0x` prefix for hex (`0xD6`), `0b` for binary (`0b11010110`), or a trailing letter. Dropping the marker is how `10` ends up ambiguous — it's *two* in binary, *ten* in denary, *sixteen* in hex.

> [!tip] Reading signpost · 阶段停靠路标
> - **IGCSE (`0478` §1.1) & IB CS (`A1.2.1`):** master everything up to **Exam Notes** — unsigned conversions among denary, binary (up to 16 bits) and hexadecimal, plus *why* hardware uses binary and humans read hex.
> - **AS (`9618` §1.1):** keep going into **Beyond Syllabus** for Binary-Coded Decimal (BCD), then step directly to [[Two's Complement]] (signed integers) and [[Storage Units (Vocab)]] (kibi vs kilo prefixes).

## Why these bases?

- **Why binary for the hardware?** Two states is the *fewest* a system can have and still carry information, and "fewest" buys reliability: a wire that only has to be clearly-low or clearly-high tolerates noise and voltage drift that would scramble a ten-level signal. The transistor is a switch; the [[Logic Gates|gate]] is built from switches; the whole machine is therefore native to base 2. (The bit as the unit of information is the subject of [[Information Theory]].)
- **Why hex for the humans?** `11010110` is error-prone to read, copy, or dictate; `D6` is two characters and maps back to the bits with zero calculation. Hex is *compression for eyeballs* — a faithful, reversible shorthand for binary that respects the nibble/byte boundary. You'll see it everywhere bytes are shown raw: colours (`#FF8800`), memory addresses, MAC addresses, hash digests, error codes.
- **Why not denary in the hardware?** Because ten isn't a power of two, denary digits don't align to bits, and no cheap component reliably holds ten distinct states. (Early machines *did* try denary — see Beyond Syllabus — and it lost.)

## Worked examples

### Example 1 — Read a byte three ways

Convert `1101 0110₂` to both denary and hexadecimal.

*Trigger:* 8-bit unsigned binary string asked in both human-quantity (denary) and byte-shorthand (hex) forms. *Tool:* powers-of-two place-value sum for denary; right-aligned 4-bit nibble grouping ($16 = 2^4$) for hex.

- **Denary:** place values with bit `1` are $128, 64, 16, 4, 2 \implies 128 + 64 + 16 + 4 + 2 = \mathbf{214}$.
- **Hexadecimal:** split into nibbles `1101` ($= 13 = \text{D}$) and `0110` ($= 6$) $\implies \mathbf{\text{0xD6}}$. One byte, three spellings of 214.

### Example 2 — Unpack a CSS colour channel

The CSS colour `#2563EB` packs three 1-byte channels `(red, green, blue)`. Express the red channel in denary and 8-bit binary.

*Trigger:* 6-digit hex colour code (`#RRGGBB`), two hex digits per byte. *Tool:* slice the leading byte (`25`), weight by $16^1, 16^0$ for denary, and expand each hex digit to 4 bits for binary.

- **Red byte:** `0x25` $= 2 \times 16 + 5 = \mathbf{37}$ (out of 255).
- **8-bit binary:** `2` $\to$ `0010`, `5` $\to$ `0101` $\implies$ **`0010 0101`**. (Isolating a channel arithmetically from the 24-bit integer uses masks and shifts in [[Bitwise Operations]].)

### Example 3 — Convert 200 to 8-bit binary and hexadecimal

*Trigger:* positive denary integer $\le 255$ to convert both ways. *Tool:* greedy subtraction of powers of two ($128, 64, 32, 16, 8, 4, 2, 1$), then 4-bit nibble grouping to cross-check in hex.

- Subtract powers: $200 - 128 = 72$; $72 - 64 = 8$; $8 - 8 = 0$ $\implies$ columns $128, 64, 8$ are `1` $\implies$ **`1100 1000`**.
- Nibbles: `1100` $= 12 = \text{C}$, `1000` $= 8$ $\implies$ **`0xC8`**. Check: $12 \times 16 + 8 = 200$. ✓

## Check your understanding

1. Without converting through denary, write `101110₂` in hexadecimal. What mistake happens if you group bits from the left instead of the right?
2. Which represents the larger quantity: `0x3F` or `0011 1111₂`? Answer in one sentence without converting either to denary.
3. A status indicator uses colour `#0A80FF`. Give the denary value (`0–255`) of all three RGB channels, and write the green channel as an 8-bit binary byte.

> [!success]- Check your reasoning
> 1. **`0x2E`.** Group into fours **from the right** (pad the left with zeros): `0010 1110₂` $\to$ `2` and `E` ($14$). Grouping from the left (`1011 10` $\to$ `B` and `2`?) misassigns every column's power of two.
> 2. **They are equal.** Expand `0x3F` nibble by nibble: `3` $= \text{0011}_2$ and `F` $= \text{1111}_2$, which is literally `0011 1111₂`.
> 3. **Red** `0x0A` $= 10$; **Green** `0x80` $= 8 \times 16 + 0 = 128$, which in 8-bit binary is **`1000 0000`**; **Blue** `0xFF` $= 15 \times 16 + 15 = 255$.

## Common Misconceptions

### 1. "Binary numbers are different from 'real' numbers"

`1011` and `11` are the *same quantity* in two notations, like "eleven" and "XI." Conversion doesn't transform the number; it re-spells it. Once you internalise "same value, different column weights", binary stops feeling foreign.

**Fix.** Always convert back and check you land on the original value.

### 2. "Leading zeros change the value / you can drop trailing structure"

`0100 1101` and `1001101` are equal — leading zeros only set the *width* (how many bits the field is, e.g. 8 for a byte). Width matters for storage and for [[Two's Complement|two's complement]], but not for the value.

**Fix.** Pad to the stated width (8-bit, 16-bit) for the format, but know the value is unchanged.

### 3. "Hex is a whole separate number system you also have to learn"

Hex is *just grouped binary*. You never really do hex arithmetic in your head — you chunk bits into fours. Once you see `16 = 2⁴`, hex stops being a third thing to memorise and becomes a lens on binary.

**Fix.** Learn the 16 nibble↔hex patterns once; after that, hex is pattern-matching, not calculation.

### 4. "`10` means ten"

Only in denary. `10` is two in binary, sixteen in hex. Whenever a base isn't obvious from context, the notation must say which — subscript, `0x`/`0b`, or words.

**Fix.** Write the base marker; read it before you trust a digit string.

## Exam Notes

### Cambridge 0478 (IGCSE), §1.1 Number systems

1 "Understand how and why computers use binary to represent all forms of data" ("Any form of data needs to be converted to binary to be processed by a computer"; "Data is processed using logic gates and stored in registers"). 2(a) "Understand the denary, binary and hexadecimal number systems" (bases 10, 2 and 16); 2(b) "Convert between (i) positive denary and positive binary (ii) positive denary and positive hexadecimal (iii) positive hexadecimal and positive binary", with "Values used will be integers only", "Conversions in both directions" and "Maximum binary number length of 16-bit". 3 "Understand how and why hexadecimal is used as a beneficial method of data representation": the areas where it is used should be identified, and "Hexadecimal is easier for humans to understand than binary, as it is a shorter representation of binary". Points 4–6 (8-bit addition and overflow, logical shifts, two's complement) are [[Overflow and Underflow]] and [[Two's Complement]].

### Cambridge 9618 (AS Level), §1.1 Data Representation

"Show understanding of different number systems": "Use the binary, denary, hexadecimal number bases and Binary Coded Decimal (BCD) and one's and two's complement representation for binary numbers" and "Convert an integer value from one number base/representation to another"; "Describe practical applications where Binary Coded Decimal (BCD) and Hexadecimal are used". The same row asks for "binary magnitudes and the difference between binary prefixes and decimal prefixes" (kibi/kilo, mebi/mega, gibi/giga, tebi/tera), which [[Storage Units (Vocab)]] carries; BCD is in [[Floating-Point Representation]]'s neighbourhood and the signed forms in [[Two's Complement]].

### IB Computer Science (2027 guide), A1.2.1

"Describe the principal methods of representing data": "The representation of integers in binary and hexadecimal"; "Conversion of binary and hexadecimal integers to decimal, and vice versa"; "Conversion of integers from binary to hexadecimal, and vice versa". The same skill set as 0478, plus the *why* of each base.

### Where this is *not* examined

AP Computer Science A does not test number-base conversion; Java's `int` behaviour rests on it, which is why the Java companions refer here. No mathematics board on file examines bases.

## Connections

- **Prerequisite:** [[Laws of Indices]] — place value is powers of the base: $b^2, b^1, b^0$ to the left of the point and $b^{-1}, b^{-2}$ to the right, so every conversion here is an exercise in indices.
- **Next, into hardware:** [[Logic Gates]] — the 0 and 1 this card names are the two voltage states a gate switches between; number bases are "what those 0s and 1s spell", and [[The Transistor as a Switch — How Analog Becomes Digital]] is why hardware settled on two states.
- **Sibling unit:** [[Information Theory]] — the **bit** as the *unit of information* (Shannon), the quantitative companion to the bit as a *digit* here.
- **Next:** [[Two's Complement]] — how those bits represent **negative** integers, plus binary addition, overflow, and shifts; then text/sound/image encoding and compression fill out the Data Representation bay.
- **History:** [[Stories/The Boolean-to-Silicon Bridge]] — how two-state logic became the substrate of every computer.

---

## Beyond Syllabus

### Other bases worth meeting

**Octal** (base 8, three bits per digit) was big in the era of 12- and 36-bit machines and still survives in Unix file permissions (`chmod 755`). **Base 64** packs three bytes into four printable characters and is how binary rides through text-only channels (email attachments, data URLs). **Babylonian base 60** is why we still have 60 seconds, 60 minutes, and 360°; **base 12** (duodecimal) has fans because 12 has more divisors than 10. The choice of 10 itself is pure anatomy — ten fingers — not mathematics, which is the same "anthropocentric vs natural" point [[Stories/The Hidden Number]] makes about base-10 logarithms.

### Decimal computers really were tried

The earliest electronic computer, **ENIAC (1945)**, counted in *decimal*, using ten-position ring counters — and it was a tangle of tubes for it. **Binary-coded decimal (BCD)**, which stores each decimal digit in its own nibble, survives in places where exact decimal matters (financial systems, the displays in some calculators) precisely because it dodges the rounding of binary fractions. But for general computation, binary's hardware simplicity won decisively.

### The most efficient base

If you measure a base by "radix economy" — roughly, digits needed × distinct symbols per digit — the theoretical optimum is base $e \approx 2.718$, and among integers **base 3** beats base 2. A few experimental machines (the Soviet **Setun**, 1958) used *balanced ternary* ($-1, 0, +1$) and it's genuinely elegant — negation is free, rounding is trivial. Binary still won, because two-state components are so much cheaper and more reliable to build than three-state ones. Engineering beat numerology, the same way it did in [[Sorting|quicksort vs the "optimal" sorts]].

## Notation Reference

| Symbol | Meaning |
|--------|---------|
| $b$ | the **base** / radix — column weights are powers of $b$ |
| $1011_2$ | subscript marks the base (here, binary) |
| `0x` / `0b` | prefixes for hexadecimal / binary (e.g. `0xD6`, `0b1011`) |
| bit | a single binary digit (0 or 1) |
| nibble | 4 bits = one hex digit |
| byte | 8 bits = two hex digits = values 0–255 |
| A–F | the hex digits for 10–15 |
