---
chinese: 系外行星 (xìwài xíngxīng)
aliases:
  - 系外行星
  - 太阳系外行星
  - Extrasolar Planets
prerequisites:
  - "[[Centre of Mass]]"
  - "[[Gravitational Fields]]"
  - "[[Doppler Effect]]"
  - "[[Stellar Luminosity and Size]]"
  - "[[Diffraction]]"
  - "[[The Solar System]]"
leads_to: []
tags:
  - subject/physics
  - domain/astronomy
  - level/A-Level
  - level/IB-HL
  - level/university
  - level/enrichment
  - type/deep
  - type/derivation
  - type/concept
  - notation/radial-velocity-semi-amplitude
  - notation/transit-depth
  - misconception/planet-orbits-stationary-star
  - misconception/rv-gives-exact-mass
  - misconception/transit-sees-planet-directly
  - misconception/all-solar-systems-look-like-ours
  - misconception/bigger-radius-always-means-heavier
---

# Exoplanets 系外行星

> *In October 1995, Michel Mayor and Didier Queloz announced a planet half the mass of Jupiter whipping around the Sun-like star 51 Pegasi once every **4.23 days** — eight times closer than Mercury is to our Sun. Nobody had ever photographed it. In fact, an Earth-like planet next to a Sun-like star is **a billion times fainter** than its host, buried inside the glare of a lighthouse viewed from kilometres away. Yet astronomers have now catalogued more than five thousand worlds around other stars, weighed them, measured their radii, and even sniffed water and carbon dioxide in their skies. Every single trick relies on physics you already know: centre of mass, Kepler's laws, the Doppler shift, geometry, and diffraction.*

## Definition

### Formal

An **exoplanet** (or **extrasolar planet**) is a planet orbiting a star other than the Sun (or a free-floating planetary-mass object below the deuterium-burning threshold, $\approx 13\,M_J$). Because direct light from a planet is overwhelmed by its host star, most exoplanets are detected and characterised through **three complementary physical channels**:

1. **Radial-velocity (Doppler) wobble:** The star and planet orbit their common [[Centre of Mass|barycentre]]. Measuring the periodic line-of-sight velocity amplitude $K$ of the star's spectral lines gives the planet's **minimum mass** $M_p \sin i$:
   $$\boxed{\;K = \left(\frac{2\pi G}{P}\right)^{1/3}\frac{M_p \sin i}{(M_* + M_p)^{2/3}}\frac{1}{\sqrt{1 - e^2}}\;}$$
2. **Transit photometry:** When an orbit is viewed nearly edge-on ($i \approx 90^\circ$), the planet crosses the star's disc once per period $P$, reducing the received radiant flux by the ratio of cross-sectional areas:
   $$\boxed{\;\frac{\Delta F}{F} = \left(\frac{R_p}{R_*}\right)^2\;}$$
3. **Direct imaging:** Masking the host star's glare with a coronagraph and resolving the planet beyond the telescope's [[Diffraction|Rayleigh diffraction limit]] $\theta \approx 1.22\,\lambda / D$ isolates the planet's own photons directly — cleanest in the **infrared**, where young, warm giant planets glow brightly relative to their star.

Combining radial-velocity mass $M_p$ with transit radius $R_p$ (and using the transit itself to pin down $\sin i \approx 1$) yields the planet's **mean bulk density**:

$$\boxed{\;\rho = \frac{M_p}{\frac{4}{3}\pi R_p^3}\;}$$

which tells us whether an unseen world is made of iron and rock, water and ice, or an inflated envelope of hydrogen and helium.

### Intuitive

Imagine trying to spot a tiny moth circling a blinding streetlamp from two kilometres away at night. Looking directly for the moth is almost hopeless — the glare swamps it by a billion to one. So you turn the streetlamp itself into your instrument:
- Watch its brightness for a tiny repeating **dip** whenever the moth crosses the front of the glass (**transit**).
- Watch the lamp's light shift faintly blue and red as a surprisingly heavy moth tugs the lamp gently back and forth (**radial velocity**).
- Only when a bright moth flies wide of the bulb can you hold a coin over the glare and photograph the moth itself (**direct imaging**).

### 中文锚点

晚上隔着两公里远看一盏刺眼的路灯，想找到一只绕着灯泡飞的小飞蛾，直接盯着看几乎毫无希望——灯泡的强光比飞蛾亮十亿倍，飞蛾完全淹没在眩光里。天文学家寻找太阳系外的行星时，面对的正是这种困局。既然看不清“飞蛾”，他们就转而死死盯住“路灯”本身：要是行星刚好从恒星正前方经过，挡住恒星表面的一小块，星光就会每隔一个公转周期微微暗下一点；要是行星绕转时靠引力把恒星也拽得轻轻来回晃，那么恒星朝我们靠近、再远离时，星光的颜色就会极其细微地一会儿偏蓝、一会儿偏红；只有碰上那种离恒星足够远、自身又够亮的行星，天文学家才会动用一块精密遮光板（日冕仪），像竖起大拇指挡住灯光那样把恒星的光遮掉，直接拍下旁边那颗微弱的小光点。系外行星探测的精妙之处，就在于把恒星本身当成一块读数表——从它几乎察觉不到的晃动和明暗起伏里，反推出一颗从未直接露面的行星有多重、多大，甚至看出它到底是岩石做的还是气体做的。

![[exoplanets-methods-comic.webp|740]]

---

## Key Vocabulary

| English | 中文 | Meaning / gotcha |
|---|---|---|
| exoplanet / extrasolar planet | 系外行星 | planet orbiting a star other than the Sun |
| barycentre | 质心（共同质心） | the centre of mass of the star–planet pair; both bodies orbit it |
| radial velocity $v_r$ | 视向速度 | velocity component **along the line of sight** (positive = receding / redshift) |
| semi-amplitude $K$ | 半振幅 | peak radial velocity of the star's sinusoidal wobble ($v_r = K\sin\omega t$) |
| inclination $i$ | 轨道倾角 | angle between the orbital axis and line of sight ($i = 90^\circ$ edge-on, $i = 0^\circ$ face-on) |
| transit / light curve | 凌星 / 光变曲线 | drop in stellar flux as a planet crosses the star's disc |
| transit depth $\Delta F/F$ | 凌星深度 | fractional brightness drop $(R_p/R_*)^2$, often quoted in **ppm** ($1\% = 10{,}000\text{ ppm}$) |
| Hot Jupiter | 热木星 | gas giant orbiting within $\sim 0.1\text{ AU}$ of its star ($P$ of a few days) |
| Super-Earth / Sub-Neptune | 超级地球 / 亚海王星 | planets between Earth and Neptune in size ($1\text{–}4\,R_\oplus$), absent in our Solar System |
| coronagraph | 日冕仪 | optical mask inside a telescope that blocks starlight to reveal faint companions |
| transmission spectroscopy | 透射光谱学 | measuring slight variations in transit depth with wavelength to read atmospheric gases |

---

## 1. The Star's Wobble — Radial Velocity from Centre of Mass & Doppler Shift

A star does **not** sit nailed to the centre of an orbit while planets circle it. By Newton's third law, the planet pulls on the star with the exact same gravitational force that the star exerts on the planet, so **both bodies orbit their shared [[Centre of Mass|barycentre]]** on opposite sides with the same orbital period $P$.

### Deriving the radial-velocity amplitude $K$

Consider a circular orbit ($e = 0$) with separation $a = r_* + r_p$ between star (mass $M_*$) and planet (mass $M_p$).

1. **Barycentre balance ([[Centre of Mass]]):**
   $$M_* r_* = M_p r_p \implies r_* = \frac{M_p}{M_* + M_p}\,a.$$
   Even a modest planet moves a star measurably: for **Jupiter and the Sun** ($M_J/M_\odot \approx 9.55 \times 10^{-4}$, $a = 5.20\text{ AU}$), the barycentre lies **$742{,}000\text{ km} = 1.07\,R_\odot$** from the Sun's centre — **outside the Sun's physical surface!**
2. **Star's orbital speed $v_*$:**
   $$v_* = \frac{2\pi r_*}{P} = \frac{2\pi a}{P}\frac{M_p}{M_* + M_p}.$$
3. **Eliminate $a$ using Kepler's third law ([[Gravitational Fields]]):**
   In the two-body problem, the gravitational force $G M_* M_p / a^2$ provides the star's centripetal force $M_* \omega^2 r_* = M_* (2\pi/P)^2 \frac{M_p}{M_* + M_p} a$, giving:
   $$a = \left(\frac{G(M_* + M_p) P^2}{4\pi^2}\right)^{1/3}.$$
4. **Substitute $a$ into $v_*$ and project along the line of sight:**
   If the orbital plane is tilted by inclination $i$ ($i = 90^\circ$ edge-on, $i = 0^\circ$ face-on), the telescope only sees the **line-of-sight component** $K = v_* \sin i$:
   $$\boxed{\;K = \left(\frac{2\pi G}{P}\right)^{1/3}\frac{M_p \sin i}{(M_* + M_p)^{2/3}} \approx \left(\frac{2\pi G}{P}\right)^{1/3}\frac{M_p \sin i}{M_*^{2/3}} \quad (M_p \ll M_*).\;}$$

How is a wobble of tens of metres per second detected across light-years? By the non-relativistic [[Doppler Effect]] on the star's atomic absorption lines ([[Energy Levels and Line Spectra]]):

$$\frac{\Delta\lambda}{\lambda_0} = \frac{v_r}{c}.$$

When the star swings **towards** Earth ($v_r < 0$), every absorption line shifts slightly to shorter wavelength (**blueshift**); half an orbit later, as it swings **away** ($v_r > 0$), every line shifts to longer wavelength (**redshift**).

### What the numbers say (verified in [`exoplanets-lab.py`](exoplanets-lab.py))

Look at how brutally $K \propto M_p P^{-1/3} M_*^{-2/3}$ favours **heavy, close-in planets around lightweight stars**:

| System | Orbit $a$ / Period $P$ | Star barycentre offset $r_*$ | Wobble $K$ ($\sin i = 1$) | Doppler shift $\Delta\lambda/\lambda_0$ |
|---|---|---|---|---|
| **51 Pegasi b** (1995 Nobel Prize) | $0.053\text{ AU}$ / $4.23\text{ d}$ | $3{,}190\text{ km}$ ($0.005\,R_\odot$) | **$54.8\text{ m s}^{-1}$** | $1.83 \times 10^{-7}$ |
| **Jupiter around Sun** | $5.20\text{ AU}$ / $11.86\text{ yr}$ | $742{,}000\text{ km}$ (**$1.07\,R_\odot$**) | **$12.5\text{ m s}^{-1}$** | $4.16 \times 10^{-8}$ |
| **Proxima Centauri b** ($0.122\,M_\odot$ dwarf) | $0.049\text{ AU}$ / $11.2\text{ d}$ | $191\text{ km}$ | **$1.24\text{ m s}^{-1}$** | $4.15 \times 10^{-9}$ |
| **Earth around Sun** | $1.00\text{ AU}$ / $1.00\text{ yr}$ | $449\text{ km}$ | **$0.09\text{ m s}^{-1}$** (`9 cm/s`) | $2.98 \times 10^{-10}$ |

Pause and marvel at the engineering: spotting 51 Pegasi b meant measuring a shift of $\Delta\lambda \approx 0.0001\text{ nm}$ across thousands of spectral lines simultaneously — roughly **one-thousandth of a pixel** on the spectrograph detector! Detecting an Earth twin around a Sun-like star demands **$9\text{ cm s}^{-1}$** precision (walking speed of a tortoise), right at the frontier of modern laser-comb spectrographs like ESPRESSO.

### The $\sin i$ degeneracy — why RV alone gives only a minimum mass

Radial velocity measures **only** the product $M_p \sin i$, never $M_p$ and $\sin i$ separately:
- A $0.5\,M_J$ planet viewed edge-on ($i = 90^\circ, \sin i = 1$) produces the **exact same wobble** as a $1.0\,M_J$ planet tilted at $i = 30^\circ$ ($\sin i = 0.5$).
- Therefore, radial velocity alone yields a **lower bound** on the planet's mass: $M_{\min} = M_p \sin i \le M_p$. To break the $\sin i$ degeneracy, you need a second measurement that pins down $i$ — most powerfully, a **transit**!

---

## 2. The Moth Across a Spotlight — Transit Photometry

If a planet's orbital plane happens to line up nearly edge-on with Earth, the dark planet marches across the glowing face of its star once every orbit, casting a shadow that reaches our telescopes.

![[exoplanets-rv-and-transit.svg|800]]

### Reading a transit light curve

Treating the star as a uniform disc of area $\pi R_*^2$ and the opaque planet as blocking an area $\pi R_p^2$ (ignoring the planet's tiny thermal glow and subtle stellar limb darkening):

$$\frac{\Delta F}{F} = \frac{\pi R_p^2}{\pi R_*^2} = \left(\frac{R_p}{R_*}\right)^2.$$

Four contact points ($t_1, t_2, t_3, t_4$, Panel B above) encode far more than the planet's radius:
- **Repeat interval** between consecutive dips $\to$ **orbital period $P$** (and via Kepler's third law, orbital radius $a$ once $M_*$ is known from stellar spectroscopy).
- **Flat-bottom depth $\Delta F/F$** $\to$ **radius ratio $R_p / R_*$** (and thus $R_p$ once $R_*$ is known from [[Stellar Luminosity and Size]]).
- **Duration $T_{14} = t_4 - t_1$ and ingress/egress steepness ($t_2 - t_1$):** For a central circular transit ($i = 90^\circ$, impact parameter $b = 0$), the planet sweeps a chord of length $2(R_* + R_p)$ at speed $2\pi a / P$:
  $$T_{14}(b = 0) = \frac{P}{\pi}\arcsin\!\left(\frac{R_* + R_p}{a}\right) \approx \frac{P(R_* + R_p)}{\pi a}.$$
  A grazing orbit ($i$ slightly below $90^\circ$) cuts a shorter chord, making the dip narrower and more V-shaped — which pins down the **inclination $i$**!

### Why transits are rare — and why red dwarfs are goldmines

For a randomly oriented circular orbit, a transit happens only if the line of sight falls within an angle $\theta \approx (R_* + R_p)/a$ of the orbital plane. Integrating over all orientations on the sphere gives the **geometric transit probability**:

$$\boxed{\;P_{\rm tr} = \frac{R_* + R_p}{a} \approx \frac{R_*}{a}.\;}$$

Check the numbers from [`exoplanets-lab.py`](exoplanets-lab.py):

| System | Transit depth $\Delta F/F$ | Geometric probability $P_{\rm tr}$ | Central duration $T_{14}$ |
|---|---|---|---|
| **HD 209458 b** (Hot Jupiter, 1999) | **$1.40\%$** ($14{,}000\text{ ppm}$) | **$12.8\%$** (1 in 8!) | $3.45\text{ hr}$ |
| **Jupiter across Sun** | **$1.01\%$** ($10{,}100\text{ ppm}$) | **$0.10\%$** (1 in 1,000) | $32.6\text{ hr}$ |
| **Earth across Sun** | **$0.0084\%$** ($84\text{ ppm}$) | **$0.47\%$** (1 in 215) | $13.1\text{ hr}$ |
| **TRAPPIST-1 e** ($0.119\,R_\odot$ ultra-cool dwarf) | **$0.50\%$** ($5{,}000\text{ ppm}$) | **$2.03\%$** (1 in 50) | $0.95\text{ hr}$ |

Look at that last row! An Earth-sized planet crossing a Sun-like star dims it by just **84 parts per million** — impossible through Earth's turbulent atmosphere, which is why NASA launched the **Kepler** space telescope to stare continuously at **150,000 stars** at once (beating the $0.47\%$ geometric odds by sheer sample size). Around the tiny red dwarf **TRAPPIST-1** ($R_* = 0.119\,R_\odot$), an Earth-sized world in the temperate zone creates a **$0.50\%$ dip — 60 times deeper** — and transits every 6 days instead of once a year!

---

## 3. Direct Imaging — The Firefly Beside a Lighthouse

Why not just take a photograph of an exoplanet? Two brutal optical barriers stand in the way:

1. **Angular resolution ([[Diffraction]]):** A planet at separation $a$ (in $\text{AU}$) orbiting a star at distance $d$ (in parsecs, $\text{pc}$) subtends an angle $\theta = a/d$ in arcseconds. For an Earth twin ($1\text{ AU}$) at $10\text{ pc}$ ($\sim 32.6\text{ ly}$), $\theta = 0.10'' = 4.85 \times 10^{-7}\text{ rad}$. By the Rayleigh criterion $\theta_{\min} = 1.22\,\lambda / D$, separating the planet's Airy disc from the star's requires a telescope mirror diameter of at least **$D \approx 1.4\text{ m}$ in visible light ($550\text{ nm}$)** or **$5.5\text{ m}$ in near-infrared ($2.2\,\mu\text{m}$)** — *and* either spaceflight or adaptive optics to cancel atmospheric twinkling.
2. **Flux contrast:** An Earth-sized planet reflecting sunlight with geometric albedo $A_g \approx 0.3$ intercepts a fraction $\pi R_p^2 / (4\pi a^2)$ of the star's light, giving a reflected visible contrast of
   $$\frac{F_p}{F_*} \sim A_g \left(\frac{R_p}{a}\right)^2 \approx 0.3 \left(\frac{6.37 \times 10^6}{1.50 \times 10^{11}}\right)^2 \approx \mathbf{5 \times 10^{-10}}$$
   — roughly **one part in two billion**!

**How astronomers beat the contrast wall:** switch to the **infrared** and target **young, massive, wide-orbit gas giants**. A newborn Jupiter-class planet (only tens of millions of years old) is still glowing with leftover gravitational-contraction heat at $T_p \sim 1000\text{ K}$. At infrared wavelengths (on the long-wavelength tail of the blackbody curves in [[Stellar Luminosity and Size]]), the star/planet brightness ratio collapses from $10^{10}:1$ down to **$10^4\text{–}10^6:1$**. Place a **coronagraph** (an internal black mask that blocks the star's central Airy peak) inside an 8–10 metre telescope with adaptive optics, and you can actually watch planets orbit in time-lapse — as astronomers have done for the **four giant planets around HR 8799** ($15\text{–}70\text{ AU}$ out, captured in a multi-year orbital movie!).

---

## 4. What the Data Reveal — Mass, Radius, and a Surprising Universe

When a planet is observed by **both** transit photometry (giving $R_p$ and confirming $i \approx 90^\circ$) **and** radial velocity (giving true mass $M_p$), we can plot it on the **Mass–Radius diagram** and compute its mean bulk density $\rho = M_p / (\frac{4}{3}\pi R_p^3)$:

![[exoplanets-mass-radius-map.svg|820]]

Three discoveries from this chart overturned everything astronomers assumed from studying [[The Solar System]] alone:

1. **Hot Jupiters and planetary migration:** Giant planets like **51 Pegasi b** and **HD 209458 b** could *not* have formed where they sit today — at $0.05\text{ AU}$ it is far too hot for ice to condense and build a giant core. They must have formed beyond the snow line and **migrated inward** through the protoplanetary disc. Worse, intense starlight heats HD 209458 b so violently that it puffs up to $1.36\,R_J$ at just $0.69\,M_J$ — a bulk density of **$0.36\text{ g cm}^{-3}$**, less dense than cork!
2. **Super-Earths and Sub-Neptunes — the most common worlds in the galaxy:** Our Solar System has a glaring gap between Earth ($1\,R_\oplus$) and Neptune ($3.9\,R_\oplus$). Yet Kepler discovered that worlds in that exact intermediate range ($1\text{–}4\,R_\oplus$) are the **most abundant planets in the Milky Way**!
3. **The Fulton Radius Valley ($1.5\text{–}2.0\,R_\oplus$):** Plot the radii of thousands of close-in Kepler planets and you find a striking **bimodal split** with a valley right around $1.5\text{–}2.0\,R_\oplus$. Below $\sim 1.5\,R_\oplus$, worlds sit tightly on the rocky iron–silicate line (**Super-Earths** like Kepler-10 b); above $\sim 2.0\,R_\oplus$, their densities drop sharply (**Sub-Neptunes** like GJ 1214 b, $\rho \approx 2.2\text{ g cm}^{-3}$, wrapped in thick $\text{H}_2/\text{He}$ or volatile envelopes). High-energy X-ray and UV radiation from the young host star boils away thin atmospheres (**photoevaporation**), stripping borderline planets down to bare rocky cores and carving out the valley.
4. **Why gas giants flatten out near $R \approx 1\,R_J$:** Add mass to a Jupiter-sized planet and it barely grows wider — from $1\,M_J$ to $10\,M_J$, gravity compresses metallic hydrogen until **electron degeneracy pressure** ([[Pauli Exclusion Principle]]) balances gravity, pinning cold gas giants near one Jupiter radius (unless extreme stellar heating inflates them like HD 209458 b).

> [!tip] Beyond syllabus — Transmission spectroscopy (reading alien skies with JWST)
> During a transit, a thin ring of starlight skims *through* the planet's atmosphere. At wavelengths where atmospheric molecules ($\text{H}_2\text{O}, \text{CO}_2, \text{CH}_4, \text{Na}$) strongly absorb light ([[Energy Levels and Line Spectra]]), the atmosphere turns opaque and the planet looks **slightly bigger** — deepening the transit by a few hundred parts per million! Plotting transit depth $\Delta F/F$ against wavelength $\lambda$ produces a **transmission spectrum**, which JWST has used to detect $\text{CO}_2$, $\text{SO}_2$ (photochemistry!), and water vapour in exoplanet atmospheres hundreds of light-years away.

---

## 5. Selection Bias — Why the Catalogue Looks the Way It Does

Every detection method has a built-in spotlight — and mistaking what is *easy to detect* for what is *common* is one of the classic traps in astrophysics:

| Method | Strongly favours | Blind spot | Key observable |
|---|---|---|---|
| **Radial velocity** | Heavy planets ($M_p \uparrow$), tight orbits ($P \downarrow$), low-mass stars ($M_* \downarrow$) | Face-on orbits ($i \approx 0^\circ$); Earth-mass planets in wide orbits | $M_p \sin i$, $P$, $e$ |
| **Transit** | Large radii ($R_p \uparrow$), tight orbits ($P_{\rm tr} \propto R_*/a$), small stars ($R_* \downarrow$) | Non-aligned orbits ($> 99\%$ of Earth-like orbits miss the disc!) | $R_p/R_*$, $P$, $i$ |
| **Direct imaging** | Young, hot, massive planets in **wide** orbits ($a \gtrsim 10\text{ AU}$) around nearby stars | Close-in planets buried inside the coronagraph mask; old cool worlds | Luminosity, spectrum, $a$ |
| **Gravitational microlensing** | Cold planets at $1\text{–}10\text{ AU}$ (even free-floating rogue planets!) via [[General Relativity\|spacetime lensing]] | One-off alignment — cannot be repeated or easily followed up | Mass ratio $M_p/M_*$ |

That is why the very first exoplanets discovered in the 1990s were almost all **Hot Jupiters**: not because Hot Jupiters are common (only $\sim 1\%$ of Sun-like stars host one!), but because they produce huge $50\text{–}100\text{ m s}^{-1}$ wobbles and $1\text{–}2\%$ transit dips every few days. Correcting for geometric probability ($P_{\rm tr} \approx R_*/a$) and detection sensitivity was what finally revealed that small rocky and sub-Neptune planets dramatically outnumber gas giants.

---

## Worked Examples

### Example 1 — Weighing an unseen world from a stellar wobble

A Sun-like star ($M_* = 1.00\,M_\odot = 1.99 \times 10^{30}\text{ kg}$) shows a periodic sinusoidal Doppler shift with period $P = 3.52\text{ days}$ ($3.04 \times 10^5\text{ s}$) and peak wavelength shift $\Delta\lambda = 5.65 \times 10^{-14}\text{ m}$ at rest wavelength $\lambda_0 = 500\text{ nm}$. Assuming a circular orbit viewed edge-on ($i = 90^\circ$) and $M_p \ll M_*$, estimate the planet's mass in Jupiter masses ($M_J = 1.90 \times 10^{27}\text{ kg}$).

- **Step 1 — Trigger:** A fractional wavelength shift $\Delta\lambda/\lambda_0 \ll 1$ of stellar lines. **Tool:** Non-relativistic [[Doppler Effect]], $K = c\,\Delta\lambda/\lambda_0$:
  $$K = (3.00 \times 10^8)\frac{5.65 \times 10^{-14}}{5.00 \times 10^{-7}} = 33.9\text{ m s}^{-1}.$$
- **Step 2 — Trigger:** Orbital period $P$ and stellar mass $M_*$ are known, and we need $M_p$ from $K$. **Tool:** Invert $K \approx (2\pi G / P)^{1/3} (M_p \sin i / M_*^{2/3})$ with $\sin 90^\circ = 1$:
  $$\left(\frac{2\pi G}{P}\right)^{1/3} = \left(\frac{2\pi \times 6.674 \times 10^{-11}}{3.04 \times 10^5}\right)^{1/3} = (1.379 \times 10^{-15})^{1/3} = 1.113 \times 10^{-5}\text{ m s}^{-1}\text{ kg}^{-1/3}.$$
  $$M_p = \frac{K\,M_*^{2/3}}{(2\pi G/P)^{1/3}} = \frac{33.9 \times (1.99 \times 10^{30})^{2/3}}{1.113 \times 10^{-5}} = \frac{33.9 \times 1.582 \times 10^{20}}{1.113 \times 10^{-5}} \approx 4.82 \times 10^{26}\text{ kg}.$$
- **Step 3 — Convert & sanity check:**
  $$M_p = \frac{4.82 \times 10^{26}}{1.90 \times 10^{27}} \approx \mathbf{0.25\,M_J} \quad (\text{about Saturn's mass!}).$$
  If the inclination $i$ were unknown, this value would strictly be the **minimum mass** $M_p \sin i = 0.25\,M_J$.

### Example 2 — Radius and bulk density from a transit + RV pair

The transiting exoplanet **TRAPPIST-1 e** orbits an ultra-cool red dwarf of radius $R_* = 0.1192\,R_\odot$ ($8.29 \times 10^7\text{ m}$), producing a transit depth of $\Delta F/F = 0.500\%$ ($5{,}000\text{ ppm}$). Independent transit-timing / mass measurements give $M_p = 0.692\,M_\oplus = 4.13 \times 10^{24}\text{ kg}$. Find (a) the planet's radius in Earth radii ($R_\oplus = 6.371 \times 10^6\text{ m}$) and (b) its mean bulk density, and classify its likely composition.

- **Step 1 — Trigger:** Fractional brightness drop $\Delta F/F$ and host radius $R_*$ given. **Tool:** Transit depth equation $\Delta F/F = (R_p/R_*)^2$:
  $$R_p = R_* \sqrt{\frac{\Delta F}{F}} = (8.29 \times 10^7)\sqrt{0.00500} = 5.86 \times 10^6\text{ m} = \mathbf{0.92\,R_\oplus}.$$
- **Step 2 — Trigger:** Both $M_p$ and $R_p$ are now known. **Tool:** Spherical bulk density $\rho = M_p / (\frac{4}{3}\pi R_p^3)$:
  $$V = \frac{4}{3}\pi (5.86 \times 10^6)^3 = 8.43 \times 10^{20}\text{ m}^3, \qquad \rho = \frac{4.13 \times 10^{24}}{8.43 \times 10^{20}} = 4{,}900\text{ kg m}^{-3} = \mathbf{4.90\text{ g cm}^{-3}}.$$
- **Step 3 — Physical reading:** Earth's mean density is $5.51\text{ g cm}^{-3}$ (compressed iron core + silicate mantle), whereas an ice/gas world like Neptune sits at $1.64\text{ g cm}^{-3}$. At $4.90\text{ g cm}^{-3}$ and $0.92\,R_\oplus$, TRAPPIST-1 e is almost certainly a **rocky terrestrial planet** with an iron–silicate interior!

---

## Check your understanding

1. Why does the radial-velocity method normally yield only a **minimum mass** $M_p \sin i$, and why does observing a **transit** of the same planet remove that ambiguity?
2. An Earth-sized planet transits a Sun-like star ($R_* = 1.0\,R_\odot$) vs an M-dwarf star ($R_* = 0.20\,R_\odot$). By what factor does the **transit depth** increase around the smaller star?
3. Why did astronomers discover dozens of **Hot Jupiters** before finding a single Earth-sized world, even though Earth-sized planets are far more common in the galaxy?
4. Two exoplanets have the same mass ($5\,M_\oplus$), but Planet A has radius $1.5\,R_\oplus$ while Planet B has radius $2.8\,R_\oplus$. Compute the ratio of their mean densities $\rho_A / \rho_B$ and explain what the difference implies about their interiors.

> [!success]- Check your reasoning
> 1. The Doppler shift measures only the line-of-sight component of the star's orbital speed ($K = v_* \sin i$), so an unknown tilt $i$ leaves $M_p$ and $\sin i$ entangled. If the planet **transits**, its orbit must be nearly edge-on ($i \approx 90^\circ$, $\sin i \approx 1$, refined precisely from the transit duration), unlocking the true mass $M_p$.
> 2. Since $\Delta F/F = (R_p/R_*)^2 \propto R_*^{-2}$, shrinking $R_*$ by a factor of $5$ increases the transit depth by **$5^2 = 25$ times**!
> 3. **Selection bias:** Hot Jupiters have huge mass, huge radius, and tiny orbital period $P$ / semi-major axis $a$, making their RV wobble ($K \propto M_p P^{-1/3}$), transit depth ($\propto R_p^2$), and geometric transit probability ($\propto R_*/a$) dramatically larger than for Earth-like worlds.
> 4. At equal mass, $\rho \propto R^{-3}$, so $\rho_A / \rho_B = (2.8 / 1.5)^3 \approx \mathbf{6.5}$. Planet A is a dense **rocky Super-Earth** (iron + silicate), while Planet B must hold a substantial low-density envelope of **water/ices and/or $\text{H}_2/\text{He}$ gas** (a **Sub-Neptune**).

---

## Common Misconceptions

### 1. "The planet orbits a stationary star."

No — gravity acts symmetrically on both bodies (Newton's third law). Both star and planet circle their shared **barycentre** on opposite sides with the same period. For Jupiter and the Sun, that barycentre sits *outside* the Sun's surface at $1.07\,R_\odot$.

### 2. "Radial velocity measures the planet's exact mass."

Without knowing the orbital inclination $i$, radial velocity measures only **$M_p \sin i$** (a lower bound). A heavy planet in a nearly face-on orbit looks identical in RV data to a lighter planet viewed edge-on.

### 3. "A transit telescope literally photographs the black dot of the planet crossing the star."

Distant stars are unresolved single-pixel points of light. Transit telescopes like Kepler and TESS do **photometry** — they measure total photon count from that dot every few minutes and detect the tiny rhythmic dip when the unseen planet blocks a fraction $(R_p/R_*)^2$ of the star's light.

### 4. "Every planetary system looks like our Solar System (small rocks inside, gas giants outside)."

We now know our Solar System is only one architecture among many: Hot Jupiters hug stars in 3-day orbits, compact resonant chains like TRAPPIST-1 pack seven Earth-sized planets inside a space smaller than Mercury's orbit, and Super-Earths/Sub-Neptunes — missing completely from our own system — dominate the galaxy.

### 5. "A larger-radius exoplanet is always more massive."

Composition matters enormously: **HD 209458 b** has $1.36\times$ Jupiter's radius yet only $0.69\times$ Jupiter's mass (density $0.36\text{ g cm}^{-3}$), and a $3\,R_\oplus$ puffy Sub-Neptune can weigh *less* than a dense $1.5\,R_\oplus$ iron-rich Super-Earth!

---

## Exam Notes

### Cambridge IGCSE 0625 & Cambridge A-Level 9702

- **Not examined as a standalone syllabus topic:** Neither `0625` (2026–28) nor `9702` (2028–30) includes exoplanet detection rows.
- **High-value synoptic practice:** Every formula derived here *is* directly examined in its parent topic — `9702 Topic 12–13` (circular orbits and Kepler's third law in [[Gravitational Fields]]), `9702 §7.3 & §25.3` ([[Doppler Effect]] $\Delta\lambda/\lambda = v/c$), `9702 §25.1–25.2` (luminosity, radiant flux, and stellar radius in [[Stellar Luminosity and Size]]), and `9702 §8.2` ([[Diffraction]]). Unseen Paper 4 context questions frequently dress these exact equations in astrophysics scenarios!

### IB Physics (2025 guide) & AP Physics (1 / 2 / C)

- **IB Physics (2025):** Exoplanets are not listed in Theme E.5 (Stellar evolution), though circular orbits (D.1), Doppler shift (C.5), blackbody radiation (B.1), and single-slit/Rayleigh resolution (C.3) all feed directly into the derivations above — making exoplanet light-curve and RV analysis an ideal **Internal Assessment (IA)** or **Extended Essay** investigation.
- **AP Physics 1, AP Physics 2, and AP Physics C: Mechanics:** No exoplanet syllabus topic; centre-of-mass two-body motion (AP-1/AP-C §2.1), universal gravitation (AP-1/AP-C §2.6), and optical Doppler/diffraction (AP-2 §14.5, §14.7) supply the exact mechanics and optics tools.

### Where it is *not* examined

- **Cambridge 0625, Cambridge 9702, IB Physics (2025), AP Physics 1, AP Physics 2, AP Physics C (Mechanics & E&M):** None of these boards directly examine exoplanet detection methods, transit geometry, the radial-velocity semi-amplitude formula, or the Mass–Radius diagram; this card is cross-topic synthesis and university-bridge enrichment.

---

## Connections

- **Mechanics & Gravity parents:** [[Centre of Mass]] — the star–planet barycentre that drives the wobble; [[Gravitational Fields]] — two-body orbits and Kepler's third law linking period $P$ to separation $a$; [[The Solar System]] — our baseline architecture of rocky inner planets and outer gas/ice giants.
- **Waves, Light & Quantum parents:** [[Doppler Effect]] — measuring radial velocity $v_r = c\,\Delta\lambda/\lambda_0$ from stellar absorption lines; [[Energy Levels and Line Spectra]] — the atomic absorption lines that serve as Doppler rulers and atmospheric transmission fingerprints; [[Stellar Luminosity and Size]] — inferring host radius $R_*$, blackbody spectra, and equilibrium temperature; [[Diffraction]] — the Rayleigh angular-resolution limit $\theta \approx 1.22\,\lambda/D$ governing direct imaging.
- **Beyond the basics:** [[Pauli Exclusion Principle]] — electron degeneracy pressure explaining why cold gas giants flatten near $1\,R_J$ regardless of added mass; [[General Relativity]] — gravitational microlensing used to find cold and free-floating exoplanets; [[Cosmology]] — the cosmic-scale twin in the Astronomy bay.

---

## LaTeX Reference

| Symbol | LaTeX | Notes |
|---|---|---|
| $K = \left(\dfrac{2\pi G}{P}\right)^{1/3}\dfrac{M_p \sin i}{(M_* + M_p)^{2/3}}$ | `K = \left(\dfrac{2\pi G}{P}\right)^{1/3}\dfrac{M_p \sin i}{(M_* + M_p)^{2/3}}` | Circular-orbit RV semi-amplitude |
| $\dfrac{\Delta F}{F} = \left(\dfrac{R_p}{R_*}\right)^2$ | `\dfrac{\Delta F}{F} = \left(\dfrac{R_p}{R_*}\right)^2` | Uniform-disc transit depth |
| $P_{\rm tr} = \dfrac{R_* + R_p}{a}$ | `P_{\rm tr} = \dfrac{R_* + R_p}{a}` | Geometric transit probability |
| $M_\oplus, R_\oplus, M_J, R_J, M_\odot, R_\odot$ | `M_\oplus, R_\oplus, M_J, R_J, M_\odot, R_\odot` | Earth, Jupiter, and Solar mass/radius units |
