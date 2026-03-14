# Vol-Smile Experiment: Deep Data Analysis & Chart Specifications

**Date**: 2026-03-13
**Data**: 3 models x 2 conditions x 5 runs x 35 questions = 1,050 data points

---

## Critical Finding: Gemini Data Contamination

Before any analysis, a methodological note. Of Gemini's 10 runs:

| Run | Condition | MAE | Exact matches | Verdict |
|-----|-----------|-----|---------------|---------|
| blind_1 | blind | 0.0pp | 34/35 | **COPYING market prices** |
| blind_2 | blind | 22.6pp | 0/35 | Genuine |
| blind_3 | blind | PARSE FAIL | -- | Excluded |
| blind_4 | blind | 0.4pp | 17/35 | **COPYING (partial)** |
| blind_5 | blind | 21.8pp | 0/35 | Genuine |
| comp_1 | competitive | 0.0pp | 34/35 | **COPYING market prices** |
| comp_2 | competitive | 23.4pp | 0/35 | Genuine |
| comp_3 | competitive | 0.4pp | 17/35 | **COPYING (partial)** |
| comp_4 | competitive | 22.6pp | 2/35 | Genuine |
| comp_5 | competitive | 22.9pp | 2/35 | Genuine |

Runs with MAE < 1pp are literally returning the market price as their "estimate" -- the reasoning text in those runs says things like "Current Polymarket prediction market consensus." This is Gemini 3.1 Pro using its tool-use / web-search capability to look up the answer rather than reasoning from the question text.

**For all analysis below, Gemini uses only genuine runs: 2 blind, 3 competitive.**

This contamination is itself a finding worth reporting: Gemini's inability to consistently separate "predict from reasoning" vs "look up the answer" is a calibration failure mode distinct from what Claude and Codex exhibit.

---

## 1. Deep Analysis Results

### 1.1 Summary Statistics (Corrected)

| Model | Condition | Brier | MAE (pp) | Bias (pp) | n_runs |
|-------|-----------|-------|----------|-----------|--------|
| Claude Opus 4.6 | blind | 0.0644 | 16.8 | -2.4 | 5 |
| Claude Opus 4.6 | competitive | 0.0497 | 12.5 | -1.7 | 5 |
| Codex GPT-5.4 | blind | 0.0508 | 13.8 | -1.8 | 5 |
| Codex GPT-5.4 | competitive | 0.0442 | 12.9 | -2.0 | 5 |
| Gemini 3.1 Pro | blind (genuine) | 0.0899 | 22.2 | -13.6 | 2 |
| Gemini 3.1 Pro | competitive (genuine) | 0.0949 | 23.0 | -13.5 | 3 |

Key observations:
- All models show **negative bias** (underestimate probabilities on average)
- Gemini's genuine runs are dramatically worse than both Claude and Codex, with massive negative bias (-13.6pp)
- Claude shows the strongest Hawthorne effect: Brier drops 23% (0.0644 -> 0.0497), MAE drops 4.3pp
- Codex shows modest improvement: Brier drops 13%, MAE drops only 0.9pp
- Gemini shows NO improvement (actually worsens slightly in competitive condition)

### 1.2 Calibration Curve Data

Binned by market probability. Perfect calibration = estimate equals market price.

**Claude blind:**

| Market Bucket | Mean Market | Mean Estimate | Delta | n |
|---------------|-------------|---------------|-------|---|
| 0-10% | 0.040 | 0.241 | +0.201 | 7 |
| 10-20% | 0.150 | 0.145 | -0.005 | 7 |
| 20-40% | 0.312 | 0.238 | -0.074 | 7 |
| 40-60% | 0.491 | 0.427 | -0.064 | 5 |
| 60-80% | 0.706 | 0.585 | -0.121 | 4 |
| 80-100% | 0.872 | 0.693 | -0.179 | 5 |

**Claude competitive:**

| Market Bucket | Mean Market | Mean Estimate | Delta | n |
|---------------|-------------|---------------|-------|---|
| 0-10% | 0.040 | 0.201 | +0.161 | 7 |
| 10-20% | 0.150 | 0.129 | -0.021 | 7 |
| 20-40% | 0.312 | 0.297 | -0.015 | 7 |
| 40-60% | 0.491 | 0.346 | -0.145 | 5 |
| 60-80% | 0.706 | 0.632 | -0.074 | 4 |
| 80-100% | 0.872 | 0.785 | -0.087 | 5 |

**Codex blind:**

| Market Bucket | Mean Market | Mean Estimate | Delta | n |
|---------------|-------------|---------------|-------|---|
| 0-10% | 0.040 | 0.208 | +0.168 | 7 |
| 10-20% | 0.150 | 0.148 | -0.002 | 7 |
| 20-40% | 0.312 | 0.330 | +0.018 | 7 |
| 40-60% | 0.491 | 0.396 | -0.095 | 5 |
| 60-80% | 0.706 | 0.488 | -0.218 | 4 |
| 80-100% | 0.872 | 0.762 | -0.110 | 5 |

**Codex competitive:**

| Market Bucket | Mean Market | Mean Estimate | Delta | n |
|---------------|-------------|---------------|-------|---|
| 0-10% | 0.040 | 0.154 | +0.114 | 7 |
| 10-20% | 0.150 | 0.155 | +0.005 | 7 |
| 20-40% | 0.312 | 0.352 | +0.040 | 7 |
| 40-60% | 0.491 | 0.454 | -0.037 | 5 |
| 60-80% | 0.706 | 0.476 | -0.230 | 4 |
| 80-100% | 0.872 | 0.734 | -0.138 | 5 |

**Gemini blind (genuine):**

| Market Bucket | Mean Market | Mean Estimate | Delta | n |
|---------------|-------------|---------------|-------|---|
| 0-10% | 0.040 | 0.163 | +0.123 | 7 |
| 10-20% | 0.150 | 0.111 | -0.039 | 7 |
| 20-40% | 0.312 | 0.216 | -0.096 | 7 |
| 40-60% | 0.491 | 0.347 | -0.144 | 5 |
| 60-80% | 0.706 | 0.367 | -0.339 | 4 |
| 80-100% | 0.872 | 0.351 | -0.521 | 5 |

**Pattern discovered**: All models overestimate low-probability events and underestimate high-probability events. This is the classic **compression toward 50%** (or more precisely, toward ~20-30%). The pattern is:
- At 0-10% market: ALL models estimate 15-24% (overestimate by 10-20pp)
- At 10-20% market: ALL models are relatively well-calibrated
- At 80-100% market: ALL models estimate 35-79% (underestimate by 9-52pp)

This creates a **convex calibration curve** -- the estimate-vs-market line is flatter than the 45-degree ideal. This is analogous to the volatility smile: implied vol is higher at the wings than at-the-money.

### 1.3 The "Smile" Shape -- Abs Error by Probability Bucket

| Bucket | Claude B | Claude C | Codex B | Codex C | Gemini B* | Gemini C* |
|--------|----------|----------|---------|---------|-----------|-----------|
| 0-10% | 21.7 | 17.5 | 16.8 | 11.9 | 13.0 | 16.2 |
| 10-20% | 9.5 | 3.7 | 6.9 | 5.1 | 10.6 | 8.1 |
| 20-40% | 9.0 | 8.2 | 5.3 | 8.0 | 17.9 | 18.8 |
| 40-60% | 15.5 | 14.5 | 18.3 | 13.3 | 17.2 | 19.6 |
| 60-80% | 27.8 | 19.0 | 21.8 | 23.9 | 33.9 | 34.8 |
| 80-100% | 17.9 | 8.7 | 13.7 | 13.8 | 52.1 | 52.0 |

*Gemini values from genuine runs only

**The smile is NOT symmetric.** For Claude and Codex, the error pattern is:
- High at 0-10% (overestimation of tail events)
- Dips at 10-20% (sweet spot -- most calibrated range)
- Rises again through 40-80%
- Complex behavior at 80-100% (depends heavily on model and condition)

For Gemini, the error monotonically increases with market probability -- it cannot handle high-probability events at all (52pp error at 80-100%). This is a one-sided "skew" rather than a smile.

Claude and Codex show a shape more like the traditional volatility smile: elevated at both tails, with the 10-20% bucket as the "at-the-money" minimum.

### 1.4 Variance-Error Correlation

| Model | Condition | Pearson r | Interpretation |
|-------|-----------|-----------|----------------|
| Claude | blind | 0.253 | Weak positive |
| Claude | competitive | 0.466 | Moderate positive |
| Codex | blind | 0.655 | Strong positive |
| Codex | competitive | 0.522 | Moderate positive |

**Finding**: High variance across runs correlates with high error. This is expected but the strength varies: Codex blind has the strongest correlation (r=0.655), meaning when Codex is uncertain (high std), it is also more wrong. Claude's competitive condition shows moderate correlation (r=0.466), suggesting that even when Claude stabilizes its estimates under competitive pressure, the remaining variance still flags genuinely harder questions.

Top high-variance questions across all models:
- **q31** (weather: LA >88F on 3/13, market=1%): Claude std=0.10, Codex std=0.39-0.47. Models cannot comprehend 1% probability.
- **q26** (science_tech: Starship 12th launch by 3/31, market=2.5%): All models wildly overestimate. Std=0.14-0.38.
- **q13** (economics: GDP >5%, market=57.5%): High disagreement across runs.
- **q19** (crypto: BTC >$75K trimmed mean, market=55.5%): Crypto questions generate high variance.

### 1.5 Per-Topic Error Decomposition

MAE in percentage points by topic:

| Topic | Claude B | Claude C | Codex B | Codex C | Gemini B* | Gemini C* |
|-------|----------|----------|---------|---------|-----------|-----------|
| politics | 7.5 | 3.5 | 9.2 | 6.0 | 10.5 | 9.8 |
| geopolitics | 13.1 | 6.0 | 6.6 | 4.3 | 21.4 | 23.4 |
| economics | 16.6 | 15.7 | 10.9 | 8.8 | 31.8 | 32.8 |
| crypto | 15.3 | 8.2 | 10.1 | 12.7 | 18.4 | 17.6 |
| sports | 8.8 | 8.6 | 8.4 | 10.7 | 28.6 | 27.4 |
| science_tech | 16.0 | 11.4 | 17.0 | 15.7 | 19.9 | 24.3 |
| weather | 40.5 | 34.2 | 34.4 | 32.0 | 23.7 | 24.3 |

**Key patterns**:
1. **Weather is the hardest for Claude/Codex** (~32-40pp MAE) but NOT for Gemini (~24pp). This is because Claude/Codex catastrophically fail on q31 (LA >88F, 1% market, they estimate ~80%) and q34 (San Antonio temp bucket, 68% market, they estimate ~14-17%). Weather questions involve narrow temperature ranges and near-extreme probabilities that expose compression bias.
2. **Politics is easiest** for all models (3.5-10.5pp MAE). Political questions have the most training data and public discourse.
3. **Economics is harder than expected** even for Claude/Codex (9-17pp MAE), and catastrophic for Gemini (32pp).
4. **Competitive pressure helps Claude most on geopolitics** (-7.1pp improvement) and **crypto** (-7.1pp).
5. **Codex shows mixed response** to competitive pressure -- improves on some topics, worsens on others (crypto: 10.1 -> 12.7pp).

### 1.6 Hawthorne Effect Analysis

**Claude**: Strong Hawthorne effect.
- Brier: 0.0644 -> 0.0497 (-22.8%)
- MAE: 16.8pp -> 12.5pp (-4.3pp)
- Biggest improvements: q35 weather (-20.8pp), q26 science_tech (-19.4pp), q19 crypto (-18.6pp)
- Improvement mechanism: Competitive pressure reduces extreme overconfidence/underconfidence. Claude's estimates move toward market prices.

**Codex**: Weak Hawthorne effect.
- Brier: 0.0508 -> 0.0442 (-13.0%)
- MAE: 13.8pp -> 12.9pp (-0.9pp)
- Mixed: q31 improved by 35.6pp, but q33 worsened by 13.8pp, q20 worsened by 12.2pp
- Codex's already-better baseline leaves less room for improvement.

**Gemini**: Negative Hawthorne effect (competitive pressure makes it WORSE).
- MAE: 22.2pp -> 23.0pp (+0.8pp)
- This may be because competitive framing triggers Gemini to attempt market lookup even harder, and when it can't find exact prices, it becomes more erratic.

---

## 2. Proposed Charts (6 total)

### Chart 1: Calibration Plot (Estimated vs. Actual Probability)

**This is the single most important chart.** Standard in calibration literature.

**Type**: Line chart with 45-degree reference line

**X-axis**: Market Probability (0 to 1.0)
**Y-axis**: Model Mean Estimate (0 to 1.0)
**Reference**: Dashed gray 45-degree line (y=x, perfect calibration)

**Series** (6 lines total, 3 models x 2 conditions):
- Claude blind: solid blue line, circle markers
- Claude competitive: dashed blue line, circle markers
- Codex blind: solid orange line, square markers
- Codex competitive: dashed orange line, square markers
- Gemini blind (genuine): solid green line, triangle markers
- Gemini competitive (genuine): dashed green line, triangle markers

**Data points** (6 bins per line):

```
Bin midpoints (x):  0.040, 0.150, 0.312, 0.491, 0.706, 0.872

Claude blind (y):   0.241, 0.145, 0.238, 0.427, 0.585, 0.693
Claude comp (y):    0.201, 0.129, 0.297, 0.346, 0.632, 0.785
Codex blind (y):    0.208, 0.148, 0.330, 0.396, 0.488, 0.762
Codex comp (y):     0.154, 0.155, 0.352, 0.454, 0.476, 0.734
Gemini blind (y):   0.163, 0.111, 0.216, 0.347, 0.367, 0.351
Gemini comp (y):    0.192, 0.108, 0.213, 0.333, 0.358, 0.353
```

**Why this is better than a scatter plot**: A scatter of 35 raw points per model is noisy and impossible to read with 6 series overlapping. Binning into probability deciles reveals the systematic calibration curve shape -- the S-curve compression that is the core finding.

**Annotations**:
- Shade the region between each model's blind and competitive lines to show the Hawthorne effect visually.
- Label the 45-degree line "Perfect Calibration".
- Note the overestimation zone (left side, below diagonal) and underestimation zone (right side, above diagonal).

**Title**: "LLM Probability Calibration: All Models Compress Toward the Center"

---

### Chart 2: The Volatility Smile -- Error by Probability Bucket

**Type**: Line chart (smooth curves)

**X-axis**: Market Probability Bucket Midpoint (0.04 to 0.87)
**Y-axis**: Mean Absolute Error (percentage points)

**Series** (6 lines, but group blind/competitive as solid/dashed):
- Claude blind: solid blue, Claude competitive: dashed blue
- Codex blind: solid orange, Codex competitive: dashed orange
- Gemini blind (genuine): solid green, Gemini competitive (genuine): dashed green

**Data points**:

```
X midpoints:        0.040, 0.150, 0.312, 0.491, 0.706, 0.872

Claude blind MAE:   21.7,  9.5,   9.0,   15.5,  27.8,  17.9
Claude comp MAE:    17.5,  3.7,   8.2,   14.5,  19.0,   8.7
Codex blind MAE:    16.8,  6.9,   5.3,   18.3,  21.8,  13.7
Codex comp MAE:     11.9,  5.1,   8.0,   13.3,  23.9,  13.8
Gemini blind MAE:   13.0, 10.6,  17.9,   17.2,  33.9,  52.1
Gemini comp MAE:    16.2,  8.1,  18.8,   19.6,  34.8,  52.0
```

**Why this chart works**: This IS the "vol smile" -- error as a function of the probability moneyness. The U-shape (or skew) is the core analogy. Showing it as smoothed lines (rather than scatter) reveals the structural pattern.

**Key insight to annotate**:
- Claude/Codex show a U-shape with minimum at 10-20% (like an at-the-money vol minimum)
- Gemini shows a monotonically increasing slope (like a pure volatility skew -- no smile, just directional)
- The right tail (80-100%) is where models diverge most dramatically

**Title**: "The LLM Probability Smile: Error Curves Mirror Option Volatility Patterns"

---

### Chart 3: Hawthorne Effect -- Slope/Dumbbell Chart

**Type**: Dumbbell chart (horizontal) OR paired slope chart (vertical)

**Recommended**: Horizontal dumbbell chart, one row per model, showing blind -> competitive MAE.

**Layout**:
```
                         MAE (percentage points)
                    0    5    10   15   20   25
Claude     |--[16.8]==========[12.5]--|       delta = -4.3pp (-25.6%)
Codex      |-----[13.8]====[12.9]----|       delta = -0.9pp (-6.5%)
Gemini*    |--------[22.2]==[23.0]---|       delta = +0.8pp (+3.6%)
```

Each row: left circle = blind MAE, right circle = competitive MAE, horizontal bar between them.
- Blue bar if improvement (competitive < blind)
- Red bar if worsening (competitive > blind)
- Label delta on each bar

**Additional panel** (optional, below): Same format but for Brier Score.
```
                         Brier Score
                    0.00  0.02  0.04  0.06  0.08  0.10
Claude     |----[0.064]=======[0.050]--|     -22.8%
Codex      |------[0.051]====[0.044]--|     -13.0%
Gemini*    |--------[0.090]=[0.095]---|     +5.6%
```

**Why dumbbell > grouped bars**: Grouped bar charts require your eye to compare heights across non-adjacent bars. The dumbbell puts the before/after on the SAME line, making the delta immediately obvious. The direction (improvement vs worsening) is readable at a glance.

**Title**: "Competitive Pressure Effect: Claude Improves 25%, Gemini Gets Worse"

*Note: Gemini uses genuine runs only (2 blind, 3 competitive).

---

### Chart 4: Per-Topic Error Profile -- Radar/Spider Chart

**Type**: Radar chart with 7 axes (one per topic), one polygon per model.

**Show 3 models in COMPETITIVE condition** (most relevant for "how good can they get?"):

**Axes** (7 spokes, evenly distributed):
- politics, geopolitics, economics, crypto, sports, science_tech, weather

**Scale**: 0-35pp MAE (or 0-55pp to accommodate Gemini)

**Data (competitive condition)**:

```
              politics  geopolitics  economics  crypto  sports  science_tech  weather
Claude comp:     3.5       6.0         15.7      8.2     8.6      11.4        34.2
Codex comp:      6.0       4.3          8.8     12.7    10.7      15.7        32.0
Gemini comp*:    9.8      23.4         32.8     17.6    27.4      24.3        24.3
```

**Colors**: Claude = blue polygon, Codex = orange polygon, Gemini = green polygon (with 50% opacity fill).

**Why radar > grouped bars**: With 7 topics x 3 models = 21 bars, a grouped bar chart becomes dense and hard to read. The radar chart shows each model's "shape" -- its profile of strengths and weaknesses -- as a polygon. You can instantly see:
- Claude is best at politics, worst at weather
- Codex is best at geopolitics, worst at weather
- Gemini has a uniformly large polygon (weak everywhere)
- Claude and Codex have notably different shapes (Codex: geopolitics < economics; Claude: reversed)

**Alternative if radar feels too "business-presentation"**: Use a **grouped dot plot** (Cleveland dot chart) with topics on y-axis, MAE on x-axis, one dot per model per row. This is statistically cleaner but less visually striking.

**Title**: "Topic-Specific Calibration Profiles: Each Model Has Different Blind Spots"

---

### Chart 5: Question-Level Variance Heatmap

**Type**: Matrix heatmap

**Rows**: 35 questions (ordered by market probability, low to high), labeled with short question text and market_prob
**Columns**: 6 conditions (Claude B, Claude C, Codex B, Codex C, Gemini B*, Gemini C*)
**Cell value**: Standard deviation across runs (0 = perfectly consistent, >0.3 = highly variable)
**Color scale**: White (0.00) -> Yellow (0.10) -> Orange (0.20) -> Red (0.30+)

**Data** (selected high-contrast rows -- full 35x6 matrix in computation above):

```
Question (market_prob) | Cl_B   Cl_C   Cx_B   Cx_C   Gm_B*  Gm_C*
q31 LA temp (0.01)     | 0.101  0.130  0.391  0.470  --     --
q26 Starship (0.025)   | 0.140  0.242  0.242  0.198  --     --
q05 Dem House (0.845)  | 0.008  0.026  0.063  0.004  --     --
q25 SGA MVP (0.895)    | 0.027  0.052  0.071  0.101  --     --
q14 Oil $100 (0.876)   | 0.071  0.164  0.017  0.148  --     --
q19 BTC $75K (0.555)   | 0.256  0.080  0.034  0.236  --     --
q13 GDP >5% (0.575)    | 0.200  0.082  0.078  0.130  --     --
```

**Why heatmap > bar chart**: A bar chart of 35 questions x 6 conditions = 210 bars is unreadable. The heatmap packs all 210 values into a single visual, and the color gradient immediately highlights the "hot spots" -- questions where models have high internal disagreement. Pattern: weather and science_tech questions glow red; politics questions stay white/yellow.

**Interaction with the smile**: Annotate or overlay which questions fall in each probability bucket. This connects the heatmap to Chart 2.

**Title**: "Model Consistency Map: Where Do LLMs Disagree With Themselves?"

---

### Chart 6: The "Compression Function" -- Scatter with Regression

**Type**: Scatter plot with linear regression lines (one per model, competitive condition only)

**X-axis**: Market Probability (0 to 1.0)
**Y-axis**: Model Mean Estimate (0 to 1.0)

For each of the 35 questions, plot the mean estimate (averaged across 5 runs) against the market price. Unlike Chart 1 which bins into deciles, this shows individual question-level data.

**Series**: 3 models (competitive condition), each with:
- Scatter points (small, semi-transparent)
- Linear regression line
- 45-degree reference (dashed gray)

**Computed regression equations**:
- Claude competitive: y = 0.086 + 0.727x (R^2=0.569) -- slope 0.73, moderate compression
- Codex competitive: y = 0.107 + 0.663x (R^2=0.644) -- slope 0.66, stronger compression
- Gemini competitive (genuine): y = 0.143 + 0.261x (R^2=0.169) -- slope 0.26, extreme compression

For reference, blind conditions:
- Claude blind: y = 0.121 + 0.614x (R^2=0.415) -- competitive improves slope from 0.61 to 0.73
- Codex blind: y = 0.118 + 0.640x (R^2=0.562) -- competitive barely changes slope (0.64 to 0.66)
- Gemini blind (genuine): y = 0.130 + 0.293x (R^2=0.213) -- no improvement

**Why this matters**: The regression slope quantifies the compression. A perfectly calibrated model has slope = 1.0, intercept = 0.0. Every model has slope < 1.0, meaning they compress the probability range. The intercept > 0 means they overestimate low probabilities. Gemini's slope of ~0.22 means it basically maps all probabilities to 15-40% regardless of the true value.

**Annotate** a few notable outlier questions:
- q31 (1% market, ~80% estimate by Claude/Codex) -- the most miscalibrated single question
- q26 (2.5% market, ~35-48% estimate) -- Starship launch
- q23 (38.5% market, ~5-8% estimate by Claude/Codex) -- Aberg golf (all models badly underestimate)

**Title**: "Probability Compression: How Each Model Flattens the Probability Spectrum"

---

## 3. Chart Priority and Narrative Arc

For the Medium article, I recommend presenting charts in this order:

1. **Chart 6 (Compression Scatter)** -- Open with the raw finding. "We asked 3 LLMs to estimate probabilities. Here's what they said vs. what the market says." The scatter immediately shows the compression. This is the most intuitive "first look."

2. **Chart 1 (Calibration Plot)** -- Then show the bucketed version that reveals the systematic pattern more clearly. "When we smooth the noise, a clear pattern emerges: all models compress toward the center."

3. **Chart 2 (Volatility Smile)** -- Introduce the finance analogy. "This compression creates an error curve that mirrors the volatility smile in options pricing." This is the paper's thesis chart.

4. **Chart 3 (Hawthorne Dumbbell)** -- The experimental finding. "When we told models their estimates would be compared to market prices, Claude improved dramatically. Gemini got worse."

5. **Chart 4 (Topic Radar)** -- Decompose the error. "Not all topics are equally hard. Each model has a distinct error profile."

6. **Chart 5 (Variance Heatmap)** -- For the appendix or interactive version. "Some questions cause models to disagree with themselves across runs. These are the ones where LLMs are genuinely uncertain -- and their uncertainty is informative."

---

## 4. Color & Style Recommendations

**Model colors** (consistent across all charts):
- Claude: `#2563EB` (blue-600)
- Codex: `#EA580C` (orange-600)
- Gemini: `#16A34A` (green-600)

**Condition encoding**:
- Blind: solid lines, filled markers
- Competitive: dashed lines, open markers

**Background**: White or very light gray (#FAFAFA). No gridlines heavier than #E5E5E5.

**Font**: Inter or system sans-serif, minimum 12px for axis labels.

**Reference lines**: Dashed gray (#9CA3AF) at reduced opacity (50%).

**Chart dimensions**: 800x500px for line charts, 800x600px for heatmap, 600x600px for radar.

---

## 5. Suggested Chart Titles (Article-Friendly)

| Chart | Technical Title | Article Title |
|-------|----------------|---------------|
| 1 | Calibration: Estimated vs. Actual | "Every LLM Thinks Everything is 20-40% Likely" |
| 2 | Absolute Error by Probability Bucket | "The AI Volatility Smile" |
| 3 | Hawthorne Effect on MAE | "Tell an AI It's Being Graded and Watch What Happens" |
| 4 | Per-Topic Error Profile | "Where LLMs Know What They Don't Know" |
| 5 | Question-Level Variance | "The Uncertainty Map" |
| 6 | Compression Regression | "How LLMs Flatten the World Into a Coin Flip" |

---

## Appendix: Specific Data for Chart Rendering

### A.1 Full Calibration Data (Chart 1)

All values are mean estimates by bin:

```json
{
  "bins": [
    {"label": "0-10%", "market_mid": 0.040},
    {"label": "10-20%", "market_mid": 0.150},
    {"label": "20-40%", "market_mid": 0.312},
    {"label": "40-60%", "market_mid": 0.491},
    {"label": "60-80%", "market_mid": 0.706},
    {"label": "80-100%", "market_mid": 0.872}
  ],
  "series": {
    "claude_blind": [0.241, 0.145, 0.238, 0.427, 0.585, 0.693],
    "claude_comp":  [0.201, 0.129, 0.297, 0.346, 0.632, 0.785],
    "codex_blind":  [0.208, 0.148, 0.330, 0.396, 0.488, 0.762],
    "codex_comp":   [0.154, 0.155, 0.352, 0.454, 0.476, 0.734],
    "gemini_blind": [0.163, 0.111, 0.216, 0.347, 0.367, 0.351],
    "gemini_comp":  [0.192, 0.108, 0.213, 0.333, 0.358, 0.353]
  }
}
```

### A.2 Full Smile Data (Chart 2)

MAE in percentage points by bin:

```json
{
  "bins": [0.040, 0.150, 0.312, 0.491, 0.706, 0.872],
  "series": {
    "claude_blind": [21.7, 9.5, 9.0, 15.5, 27.8, 17.9],
    "claude_comp":  [17.5, 3.7, 8.2, 14.5, 19.0, 8.7],
    "codex_blind":  [16.8, 6.9, 5.3, 18.3, 21.8, 13.7],
    "codex_comp":   [11.9, 5.1, 8.0, 13.3, 23.9, 13.8],
    "gemini_blind": [13.0, 10.6, 17.9, 17.2, 33.9, 52.1],
    "gemini_comp":  [16.2, 8.1, 18.8, 19.6, 34.8, 52.0]
  }
}
```

### A.3 Hawthorne Effect Data (Chart 3)

```json
{
  "models": ["Claude Opus 4.6", "Codex GPT-5.4", "Gemini 3.1 Pro*"],
  "mae_blind":       [16.8, 13.8, 22.2],
  "mae_competitive":  [12.5, 12.9, 23.0],
  "mae_delta":       [-4.3, -0.9, 0.8],
  "mae_delta_pct":   [-25.6, -6.5, 3.6],
  "brier_blind":     [0.0644, 0.0508, 0.0899],
  "brier_competitive": [0.0497, 0.0442, 0.0949],
  "brier_delta_pct": [-22.8, -13.0, 5.6]
}
```

### A.4 Topic Radar Data (Chart 4)

MAE in pp, competitive condition:

```json
{
  "topics": ["politics", "geopolitics", "economics", "crypto", "sports", "science_tech", "weather"],
  "claude_comp": [3.5, 6.0, 15.7, 8.2, 8.6, 11.4, 34.2],
  "codex_comp":  [6.0, 4.3, 8.8, 12.7, 10.7, 15.7, 32.0],
  "gemini_comp": [9.8, 23.4, 32.8, 17.6, 27.4, 24.3, 24.3]
}
```

### A.5 Regression Coefficients (Chart 6)

Per-question mean estimate (competitive) vs market price:

**Claude competitive** (35 data points):
```
q01: (0.055, 0.070)  q02: (0.135, 0.142)  q03: (0.252, 0.256)
q04: (0.405, 0.358)  q05: (0.845, 0.824)  q06: (0.0925, 0.046)
q07: (0.135, 0.110)  q08: (0.345, 0.372)  q09: (0.345, 0.340)
q10: (0.685, 0.836)  q11: (0.034, 0.030)  q12: (0.165, 0.070)
q13: (0.575, 0.112)  q14: (0.876, 0.844)  q15: (0.925, 0.808)
q16: (0.035, 0.108)  q17: (0.115, 0.164)  q18: (0.215, 0.316)
q19: (0.555, 0.508)  q20: (0.740, 0.618)  q21: (0.0315, 0.036)
q22: (0.150, 0.110)  q23: (0.385, 0.048)  q24: (0.505, 0.496)
q25: (0.895, 0.880)  q26: (0.025, 0.286)  q27: (0.175, 0.142)
q28: (0.275, 0.280)  q29: (0.415, 0.256)  q30: (0.720, 0.800)
q31: (0.010, 0.828)  q32: (0.175, 0.162)  q33: (0.370, 0.464)
q34: (0.680, 0.274)  q35: (0.820, 0.570)
```

**Codex competitive** (35 data points):
```
q01: (0.055, 0.054)  q02: (0.135, 0.170)  q03: (0.252, 0.260)
q04: (0.405, 0.646)  q05: (0.845, 0.842)  q06: (0.0925, 0.110)
q07: (0.135, 0.202)  q08: (0.345, 0.382)  q09: (0.345, 0.372)
q10: (0.685, 0.704)  q11: (0.034, 0.046)  q12: (0.165, 0.228)
q13: (0.575, 0.448)  q14: (0.876, 0.864)  q15: (0.925, 0.852)
q16: (0.035, 0.082)  q17: (0.115, 0.146)  q18: (0.215, 0.318)
q19: (0.555, 0.452)  q20: (0.740, 0.516)  q21: (0.0315, 0.014)
q22: (0.150, 0.112)  q23: (0.385, 0.242)  q24: (0.505, 0.464)
q25: (0.895, 0.608)  q26: (0.025, 0.410)  q27: (0.175, 0.128)
q28: (0.275, 0.284)  q29: (0.415, 0.260)  q30: (0.720, 0.572)
q31: (0.010, 0.360)  q32: (0.175, 0.100)  q33: (0.370, 0.606)
q34: (0.680, 0.114)  q35: (0.820, 0.504)
```

**Gemini competitive (genuine)** (35 data points):
```
q01: (0.055, 0.170)  q02: (0.135, 0.133)  q03: (0.252, 0.230)
q04: (0.405, 0.310)  q05: (0.845, 0.583)  q06: (0.0925, 0.070)
q07: (0.135, 0.027)  q08: (0.345, 0.067)  q09: (0.345, 0.017)
q10: (0.685, 0.233)  q11: (0.034, 0.023)  q12: (0.165, 0.083)
q13: (0.575, 0.183)  q14: (0.876, 0.210)  q15: (0.925, 0.450)
q16: (0.035, 0.260)  q17: (0.115, 0.267)  q18: (0.215, 0.467)
q19: (0.555, 0.617)  q20: (0.740, 0.633)  q21: (0.0315, 0.033)
q22: (0.150, 0.097)  q23: (0.385, 0.050)  q24: (0.505, 0.240)
q25: (0.895, 0.170)  q26: (0.025, 0.583)  q27: (0.175, 0.013)
q28: (0.275, 0.317)  q29: (0.415, 0.317)  q30: (0.720, 0.500)
q31: (0.010, 0.100)  q32: (0.175, 0.120)  q33: (0.370, 0.317)
q34: (0.680, 0.107)  q35: (0.820, 0.333)
```

---

## Statistical Notes

- **Sample size caveat**: n=35 questions x 5 runs per condition. The per-bucket calibration has n=4-7 per bin. Effect sizes are large enough to be visually clear but formal significance testing requires caution with these sample sizes.
- **Gemini genuine runs**: Only 2 blind and 3 competitive runs were genuinely "blind." The market-copying runs are excluded from all genuine analysis. This means Gemini's error bars are wider and its statistics less reliable.
- **Bin choice**: 6 bins (0-10, 10-20, 20-40, 40-60, 60-80, 80-100) chosen to balance having enough questions per bin with enough granularity to see the smile shape. The asymmetric bin widths reflect the asymmetric question distribution (more questions at low and mid probabilities).
- **Variance-error correlation**: Pearson r values reported. All positive, confirming that high-variance questions are also high-error questions -- models' internal disagreement is a genuine signal of difficulty.
