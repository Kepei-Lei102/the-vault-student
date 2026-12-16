---
chinese: 相对频率与期望频率 (xiāngduì pínlǜ yǔ qīwàng pínlǜ)
aliases:
  - 相对频率与期望频率
prerequisites:
  - "[[Probability Basics]]"
leads_to:
  - "[[Classifying Data]]"
  - "[[Statistical Charts]]"
tags:
  - subject/mathematics
  - domain/probability
  - domain/statistics
  - level/IGCSE
  - curriculum/OxAQA-9260
  - curriculum/Cambridge-0580
  - syllabus/9260-S10
  - syllabus/9260-S11
  - syllabus/9260-S12
  - syllabus/9260-S13
  - syllabus/0580-E8-2
  - type/concept
  - misconception/relative-frequency-equals-probability
  - type/deep
---

# Relative and Expected Frequency

## Definition

### Formal

**Relative frequency** of an event $A$ after $n$ trials:

$$\text{Relative frequency of } A = \dfrac{\text{number of times } A \text{ occurred}}{n}$$

**Expected frequency** of an event $A$ in $n$ trials:

$$\text{Expected frequency of } A = P(A) \times n$$

### Intuitive

Relative frequency answers: **"What fraction of the time did it actually happen?"** — a proportion $\dfrac{f}{n} \in [0, 1]$ estimated from real data.

Expected frequency answers: **"How many times should it happen on average in $n$ trials?"** — a theoretical count $n \times P(A)$ (which need not be a whole number).

As the number of independent trials $n$ grows, the **relative frequency** $\dfrac{f}{n}$ settles toward the theoretical probability $P(A)$ (equivalently, the ratio of observed count $f$ to expected count $nP(A)$ approaches $1$, even though the raw count difference $\lvert f - nP(A)\rvert$ typically fluctuates on the growing scale $\sqrt{n}$). This is the bridge between theory and experiment.

> [!tip] Verify it yourself (Python)
> If you know some programming, you can simulate this in a few lines:
> ```python
> import random
> n = 10000
> heads = sum(random.choice([0, 1]) for _ in range(n))
> print(f"Relative frequency: {heads/n}")
> ```
> Run it a few times — you'll see the relative frequency hover close to 0.5, and get closer as you increase `n`.

### 中文锚点

把一枚图钉随手扔到桌面上：它不像均匀硬币那样两面对称，光凭空想、靠几何对称是算不出「钉尖朝上」的概率的，唯一诚实的办法是连掷几百次，用钉尖朝上的次数除以总次数——这个从实验里量出来的比例就是**相对频率**。反过来，如果你已经知道均匀骰子掷出 6 点的概率是 $\tfrac16$，连掷 300 次时用 $300 \times \tfrac16 = 50$ 算出来的就是**期望频数**：它并不保证你这一轮正好不多不少掷出 50 个 6 点，而是标出实际次数围绕它上下波动的那个长期平均水平；随着试验次数不断增加，6 点出现次数与期望值的绝对偏差虽然还会起伏，但出现 6 点的**比例**却会越来越稳定地趋近 $\tfrac16$。

### Key Vocabulary · 术语对照

| English | 中文 | Pinyin |
|---------|------|--------|
| relative frequency | 相对频率 | xiāngduì pínlǜ |
| expected frequency | 期望频数 / 期望频率 | qīwàng pínshù |
| experimental probability | 实验概率 | shíyàn gàilǜ |
| theoretical probability | 理论概率 | lǐlùn gàilǜ |
| trial | 试验 | shìyàn |
| fair | 公平的 / 均匀的 | gōngpíng de |
| biased | 有偏的 | yǒupiān de |

> [!tip] Reading signpost · 阶段停靠路标
> - **Cambridge 0580 (C8.2 / E8.2) & OxAQA 9260 (S10–S13):** read all core sections through **Worked Examples** and **Common Misconceptions** ($f/n$, $nP(A)$, fairness vs bias, and why larger samples give more reliable proportion estimates).
> - **Cambridge 9709 P5 / 9231 P4 / IB / AP Statistics:** connect $nP(A)$ to formal binomial expectation in [[Discrete Random Variables]] and formal fairness testing in [[Chi-Squared Tests]].

---

## Notation

| Symbol | Meaning |
|--------|---------|
| $n$ | Number of trials |
| $P(A)$ | Theoretical probability of event $A$ |
| $\dfrac{f}{n}$ | Relative frequency — observed frequency $f$ out of $n$ trials |
| $P(A) \times n$ | Expected frequency — theoretical prediction |

---

## Key Facts / Properties

### Theoretical vs Experimental Probability

| | Theoretical probability | Experimental probability (relative frequency) |
|---|---|---|
| **How** | Calculated from reasoning about the situation | Calculated from data — actually doing the experiment |
| **Formula** | $P(A) = \dfrac{\text{favourable outcomes}}{\text{total equally likely outcomes}}$ | $P(A) \approx \dfrac{\text{times } A \text{ occurred}}{n}$ |
| **Requires** | A model where you can count or reason about outcomes | Real trials — no assumption about fairness needed |
| **Example** | $P(\text{heads}) = \dfrac{1}{2}$ for a fair coin | Flipped 200 times, got 112 heads → $\dfrac{112}{200} = 0.56$ |
| **Precision** | Exact | Estimate — improves with more trials |

> [!warning] "Equally likely outcomes" — be careful what you're counting
> A die with faces labelled 1, 2, 3, 3, 3, 6 is still **fair** — each face has the same $\dfrac{1}{6}$ chance of landing up. But the **results** are not equally likely: $P(3) = \dfrac{3}{6} = \dfrac{1}{2}$, while $P(1) = \dfrac{1}{6}$.
>
> The theoretical formula $P(A) = \dfrac{\text{favourable}}{\text{total}}$ counts **equally likely outcomes** — here, the 6 individual faces, not the 4 distinct numbers. This is a crucial difference from [[Set|set theory]], where $\{1, 2, 3, 6\}$ would be the set of possible results (4 elements) but says nothing about how likely each one is. In probability, each outcome can carry a different weight.

> [!info] When theoretical probability is impossible
> Some situations have no model to reason from at all. What is the probability that a drawing pin lands point-up? There's no symmetry argument — the only way to find out is to drop it many times and measure the relative frequency. Experimental probability is the **only** option when theory can't help.

### The Law of Large Numbers — Why More Trials Help

As the number of trials increases, the relative frequency gets closer to the true probability.

| Trials ($n$) | Heads | Relative frequency |
|---|---|---|
| 10 | 7 | 0.700 |
| 50 | 28 | 0.560 |
| 200 | 112 | 0.560 |
| 1000 | 513 | 0.513 |
| 10000 | 5021 | 0.502 |

The relative frequency **fluctuates** — especially with small $n$. But it **settles down** toward the theoretical value as $n$ grows. This is called the **law of large numbers**.

> [!info] Why does this happen?
> With a small number of trials, a few unusual results can dominate: 7 heads in 10 flips isn't that surprising. But with 10,000 trials, the unusual results get drowned out by the mass of typical results. The random "noise" averages out.
>
> This is not a guarantee — it's a tendency. You could theoretically flip 10,000 heads in a row. The probability of that is $\left(\dfrac{1}{2}\right)^{10000}$ — a number so small that no analogy can capture it. But "unimaginably unlikely" is not the same as "impossible." When you study astrophysics, you'll encounter the idea that the universe existing *at all* required an extraordinary chain of unlikely events. Mathematics gives us the tools to reason precisely about these extremes, even when our intuition fails.

### Expected Frequency

If you know the probability, you can predict how many times an event **should** happen:

$$\text{Expected frequency} = P(A) \times n$$

**Example:** A fair die is rolled 300 times. How many sixes do you expect?

$$\text{Expected sixes} = \dfrac{1}{6} \times 300 = 50$$

This does **not** mean you will get exactly 50 sixes. It means 50 is the **long-run average** — the number you'd get if the experiment were repeated many times and you averaged the results.

> [!warning] "Expected" doesn't mean "guaranteed" — or even "most likely"
> Expected frequency is a **long-run average**, not a promise — and it does not even have to be an integer (in $10$ rolls of a fair die, the expected number of sixes is $10 \times \tfrac16 = \tfrac53 \approx 1.67$, which no single experiment can ever hit!).
>
> For $n$ independent trials with constant probability $p$, the **exact** distribution of the count $X$ is the **binomial distribution** $B(n, p)$ ([[Discrete Random Variables]]), with mean $np$ and standard deviation $\sqrt{np(1-p)}$. In $300$ rolls ($np = 50$, $\sqrt{np(1-p)} \approx 6.45$), getting $42$ or $58$ sixes is routine, whereas $10$ or $100$ sixes strongly suggests bias. When both $np$ and $n(1-p)$ are large, that discrete binomial histogram is closely **approximated** by a bell-shaped **normal curve** centred on $np$ — a special case of the **Central Limit Theorem** (for sums/averages of independent, identically distributed variables with finite variance; see Cambridge 9231 in Exam Notes below). Note the subtle distinction between *mean* and *mode*: for $B(300, \tfrac16)$, $50$ happens to be the single most likely count ($P(X = 50) \approx 0.062$ — still only ~6.2%!), whereas for general discrete distributions the expected value is the balance point, not necessarily the most likely outcome.

### Using Relative Frequency to Test Fairness

If the relative frequency is far from the theoretical probability, the object might be **biased**.

**Strategy:**

1. Calculate the theoretical probability (assuming fair)
2. Run the experiment many times
3. Calculate the relative frequency
4. Compare — if there's a large difference with a large sample size, suspect bias

**Example:** A coin is flipped 500 times and lands heads 312 times.

Relative frequency of heads: $\dfrac{312}{500} = 0.624$

Theoretical (if fair): $0.5$

The relative frequency is 0.624, noticeably above 0.5. With 500 trials, this is a large enough sample to suggest the coin is **biased** toward heads.

But if the coin were flipped only 10 times and got 7 heads (relative frequency 0.7), that's not strong evidence of bias — small samples produce noisy results.

### Repeated Experiments Give Different Results

Two students each flip the same fair coin 50 times. Student A gets 23 heads. Student B gets 28 heads. This is **expected** — randomness means each run of an experiment gives slightly different results.

The key insight: **variability of the relative frequency (proportion) decreases as sample size increases** (its standard deviation shrinks as $\sqrt{p(1-p)/n}$, even while the standard deviation of the raw *count* grows as $\sqrt{np(1-p)}$). With 50 flips, the proportion can swing noticeably; with 10,000 flips, both students' **proportions** will almost always sit very close to $0.5$.

---

## Worked Examples

### Example 1: Relative frequency from data

A spinner is spun 80 times with these results:

| Colour | Red | Blue | Green | Yellow |
|--------|-----|------|-------|--------|
| Frequency | 24 | 18 | 22 | 16 |

(a) Find the relative frequency of landing on red.

*Trigger:* observed count ($24$) out of a stated total of trials ($80$). *Tool:* $\text{relative frequency} = f/n$.

$$\text{Relative frequency of red} = \dfrac{24}{80} = 0.3$$

(b) Is the spinner fair? *Trigger:* asked to judge fairness from observed counts. *Tool:* compare observed counts against expected counts $n \times P(\text{colour})$ under the fair-spinner model ($P = 0.25$, so $E = 0.25 \times 80 = 20$).

| Colour | Observed | Expected (if fair) |
|--------|----------|-------------------|
| Red | 24 | 20 |
| Blue | 18 | 20 |
| Green | 22 | 20 |
| Yellow | 16 | 20 |

The differences are small (at most 4 away from 20). With only 80 trials, this variation is normal — **not enough evidence to say the spinner is biased**.

### Example 2: Expected frequency

The probability that a bus arrives late is 0.15. Over the next 60 days, how many days would you expect the bus to be late?

*Trigger:* known probability ($0.15$) and number of trials ($60$ days). *Tool:* $\text{expected frequency} = n \times P(A)$.

$$\text{Expected late days} = 0.15 \times 60 = 9$$

### Example 3: Estimating probability from relative frequency

A factory tests light bulbs. Out of 2000 bulbs tested, 34 are defective.

(a) Estimate the probability that a randomly chosen bulb is defective.

*Trigger:* no theoretical symmetry gives the defect rate; a large empirical sample ($n = 2000$) is given. *Tool:* estimate $P(\text{defective}) \approx f/n$.

$$P(\text{defective}) \approx \dfrac{34}{2000} = 0.017$$

(b) The factory produces 50,000 bulbs. How many defective bulbs should they expect?

*Trigger:* extrapolate an estimated probability to a larger batch ($50{,}000$). *Tool:* $\text{expected count} = N \times \hat{p}$.

$$\text{Expected defective} = 0.017 \times 50{,}000 = 850$$

### Example 4: Comparing theoretical and experimental

A die is rolled 600 times. The results are:

| Score | 1 | 2 | 3 | 4 | 5 | 6 |
|-------|---|---|---|---|---|---|
| Frequency | 95 | 108 | 97 | 103 | 92 | 105 |

(a) What is the expected frequency of each score if the die is fair?

*Trigger:* fair 6-sided die ($P = \tfrac16$) rolled $n = 600$ times. *Tool:* $n \times P = \tfrac16 \times 600 = 100$.

(b) Does the data suggest the die is biased?

The frequencies range from 92 to 108 — all within about 8 of the expected 100. For 600 trials, this variation is normal. **No strong evidence of bias.**

(c) If instead the 6 appeared 150 times:

$$\text{Relative frequency of 6} = \dfrac{150}{600} = 0.25$$

This is significantly higher than $\dfrac{1}{6} \approx 0.167$. With 600 trials, this would suggest the die **is biased** toward 6.

---

## Common Misconceptions

### 1. "The relative frequency IS the probability"

"I flipped a coin 10 times and got 7 heads, so $P(\text{heads}) = 0.7$." ✗

**Fix:** Relative frequency is an **estimate** of probability, not the probability itself. With 10 trials, the estimate is unreliable. The theoretical probability of heads for a fair coin is still $0.5$ — the experiment just happened to give an unusual result. With more trials, the relative frequency would settle closer to $0.5$.

### 2. The gambler's fallacy

"I've flipped 5 tails in a row, so the next flip must be heads." ✗

**Fix:** Each coin flip is **independent** — the coin has no memory. After 5 tails, $P(\text{heads on next flip})$ is still exactly $\dfrac{1}{2}$. The law of large numbers says the **overall proportion** approaches 0.5 over many trials — it does not say individual results will "balance out."

### 3. Small samples prove bias

"I rolled a die 12 times and got four 6s. The die must be loaded!" ✗

**Fix:** With only 12 trials, getting four 6s (relative frequency $\dfrac{4}{12} = 0.33$, vs expected $\dfrac{1}{6} \approx 0.17$) is unusual but not impossible. Small samples are **noisy**. You need many trials (hundreds or thousands) before you can confidently claim bias.

### 4. Expected frequency means exact frequency

"$P(\text{heads}) = 0.5$ and I flip 100 times, so I'll get exactly 50 heads." ✗

**Fix:** Expected frequency is a **long-run average**, not a guarantee for any single experiment. Getting 45 or 55 heads in 100 flips is perfectly normal. The expected value tells you what happens **on average across many experiments**, not what happens in one specific experiment.

### 5. Confusing frequency with relative frequency

Students sometimes give the frequency (count) when asked for relative frequency (proportion).

"The relative frequency of red is 24." ✗

**Fix:** Relative frequency is always a fraction or decimal between 0 and 1:

$$\text{Relative frequency} = \dfrac{f}{n} = \dfrac{24}{80} = 0.3$$

> [!info] Why science is designed the way it is
> Every misconception above — treating small samples as proof, expecting exact results, assuming the next outcome will "balance out" — is a mistake that humans naturally make. Scientific research methods were designed specifically to guard against these errors:
>
> - **Large sample sizes** combat the noise in small samples (misconception 3)
> - **Replication** (repeating experiments) checks that results aren't one-off flukes (misconception 1)
> - **Control groups** prevent us from confusing correlation with causation — see [[Conditional Probability#4. Assuming conditional probability means causation|conditional probability misconception 4]]
> - **Statistical significance testing** formalises "is this difference real or just random variation?"
>
> The entire framework of modern science — from clinical drug trials to particle physics — exists because probability is unintuitive and our brains are bad at it. Understanding these misconceptions doesn't just help with exams; it helps you think clearly about evidence in the real world.

---

## Check your understanding

> [!success]- 1. A biased spinner has $P(\text{blue}) = 0.35$ and is spun $30$ times. Find the expected frequency of blue, and explain why not getting that number on a single 30-spin trial does not make the formula wrong.
> Expected frequency $= 30 \times 0.35 = 10.5$. Because $10.5$ is not even a whole number, no single 30-spin run can ever land on blue $10.5$ times — expected frequency is the **long-run average** across many repeated 30-spin experiments, not a single-run prediction.

> [!success]- 2. Student $A$ tests a suspect coin with $20$ flips ($12$ heads, relative frequency $0.60$) and Student $B$ tests it with $2000$ flips ($1180$ heads, relative frequency $0.59$). Whose estimate of $P(\text{heads})$ is more reliable, and why?
> **Student $B$'s** ($0.59$). Increasing the sample size $100$-fold shrinks the standard deviation of the **relative frequency** by $\sqrt{100} = 10$ (from $\approx 0.11$ down to $\approx 0.011$ for a fair coin), so $0.60$ in $20$ flips is ordinary random noise while $0.59$ in $2000$ flips is strong evidence of bias.

> [!success]- 3. As you flip a fair coin $n = 100$, $10{,}000$, and $1{,}000{,}000$ times, what happens to (a) the spread of the **proportion** of heads around $0.5$, and (b) the spread of the **raw count** of heads around $0.5n$?
> (a) The spread of the **proportion** $f/n$ **shrinks** toward $0$ (like $\tfrac{1}{2\sqrt{n}}$: $\pm 0.05$, $\pm 0.005$, $\pm 0.0005$).
> (b) The spread of the **raw count** $f$ actually **grows** (like $\tfrac12\sqrt{n}$: $\pm 5$, $\pm 50$, $\pm 500$ heads) — the Law of Large Numbers guarantees convergence of the *average/proportion*, never that raw counts hit $0.5n$ on the nose!

---

## Exam Notes

### OxAQA 9260

All four rows are **Core**: S10, "understand and use estimates or measures of probability from theoretical models (including equally likely outcomes), or from relative frequency" and "understand and use expected frequency"; S11, "compare experimental data and theoretical probabilities"; S12, "understand that if an experiment is repeated, this may – and usually will – result in different outcomes"; S13, "understand that increasing sample size generally leads to better estimates of probability and population characteristics". Expect a question that combines them: relative frequency from a table of trials, whether it is consistent with a fair model, and how the estimate would change with more trials.

### Cambridge 0580 (Core and Extended)

C8.2 and E8.2, Relative and expected frequencies, with identical wording on both tiers: "understand relative frequency as an estimate of probability" (the syllabus's example is a spinner) and "calculate expected frequencies" (its example, an expected value from a population). The row "includes understanding what is meant by fair, bias and random". Papers 1 and 2 are non-calculator.

### Cambridge 9231 (Further Probability and Statistics)

The formal follow-ons live here, not at IGCSE. For independent identically distributed observations with mean $\mu$ and finite variance $\sigma^2$, the Central Limit Theorem gives $\bar X \;\dot\sim\; N(\mu, \sigma^2/n)$ for large $n$ — which explains *how fast* relative frequency (the sample mean of $0/1$ Bernoulli trials, $\sigma = \sqrt{p(1-p)}$) converges: its standard error is $\sqrt{p(1-p)/n}$, so quadrupling $n$ halves the typical proportion error. §4.3 sets the $\chi^2$ goodness-of-fit test ([[Chi-Squared Tests]]), turning "is the spinner fair?" into a quantitative test with expected frequencies $E_i \ge 5$.

### Other boards

- **Cambridge 0606 / 9709:** `0606` carries no probability; `9709` Paper 5 treats formal expectation $E(X) = np$ inside [[Discrete Random Variables]] rather than as an experimental-frequency row.
- **IB Mathematics / AP Statistics:** IB AA SL (4.5) and AI SL introduce experimental probability and expected number of occurrences $np$ (note that IB AA does **not** assess confidence intervals, and places the formal CLT only in AI HL 4.13); AP Statistics covers probability as long-run relative frequency in its probability unit.

### Beyond high school — University

- The law of large numbers has two versions: the **weak** law (convergence in probability) and the **strong** law (almost sure convergence) — proving them requires measure theory
- Frequentist statistics is built entirely on relative frequency — probability *is* the long-run proportion. Bayesian statistics offers an alternative: probability as degree of belief

---

## Connections

- **Foundation:** [[Probability Basics]] — theoretical probability, sample space, equally likely outcomes
- **Application:** [[Combined Probability]] — expected frequency often uses combined probability to find $P(A)$ first
- **Formalisation:** [[Discrete Random Variables]] — lifts $n \times P(A)$ into $E(X) = np$ and the exact binomial distribution $B(n, p)$; [[Chi-Squared Tests]] tests observed vs expected counts formally
- **Testing fairness:** [[Conditional Probability]] — comparing observed vs expected connects to updating beliefs from evidence
- **Data collection & display:** [[Classifying Data]] and [[Statistical Charts]] — summarising and plotting relative frequency distributions
- **Formula-sheet reference:** [[MF19 Reference (9709)]] — neither $f/n$ nor $nP(A)$ is printed on formula sheets; both are foundational definitions.

> [!info] Beyond syllabus — How casinos price the house edge
> Casino profitability is governed by **expected net gain per unit wagered** (**house edge**), which combines probabilities *with payout ratios* — not win probability alone. On a single-zero European roulette wheel ($37$ pockets), an even-money bet on Red wins $\$1$ with probability $\tfrac{18}{37}$ and loses $\$1$ with probability $\tfrac{19}{37}$, giving the house an expected profit of $\tfrac{19}{37}(+1) + \tfrac{18}{37}(-1) = \tfrac{1}{37} \approx 2.70\%$ per dollar bet; a single-number bet loses $\tfrac{36}{37}$ of spins yet pays $35:1$ when it hits, producing the *exact same* $\tfrac{36}{37}(+1) + \tfrac{1}{37}(-35) = \tfrac{1}{37} \approx 2.70\%$ house edge! On one spin anything can happen, and the Law of Large Numbers never makes a casino loss logically *impossible* — rather, across millions of independent, bounded bets, the average profit per dollar converges **in probability** to $+2.70\,\text{cents}$ while its standard error shrinks like $1/\sqrt{n}$, making an overall loss across a year astronomically improbable.

---

## LaTeX Reference

| Symbol | LaTeX | Notes |
|--------|-------|-------|
| $\dfrac{f}{n}$ | `\dfrac{f}{n}` | Relative frequency |
| $P(A) \times n$ | `P(A) \times n` | Expected frequency |
| $\left(\dfrac{1}{2}\right)^{10000}$ | `\left(\dfrac{1}{2}\right)^{10000}` | Probability of extreme run |
