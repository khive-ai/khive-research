# Literature Review: LLM Probability Calibration and Forecasting

**Compiled**: 2026-03-13
**Purpose**: Contextualize vol-smile experiment results against the current state of the literature
**Scope**: LLM calibration, forecasting accuracy, behavioral variance, framing effects, inter-model differences

---

## 1. Overview of Literature Landscape

The academic study of LLM probability calibration has accelerated significantly from 2023 through early 2026. The field splits into two distinct strands:

1. **Confidence calibration research**: Studies asking whether LLMs correctly quantify their own uncertainty when answering knowledge questions (typically uses ECE, reliability diagrams)
2. **Forecasting calibration research**: Studies asking whether LLMs produce accurate probability estimates for future real-world events (typically uses Brier score, Brier skill score, comparison to prediction markets)

Our experiment sits firmly in the second strand, with methodological elements from the first (multiple runs, framing conditions).

---

## 2. Core Benchmarks and Reference Studies

### 2.1 ForecastBench (Karger et al., 2024/2025)

**Citation**: Karger, E., Bastani, H., Chen, Y., Jacobs, Z., Halawi, D., Zhang, F., Tetlock, P.E. (2024). "ForecastBench: A Dynamic Benchmark of AI Forecasting Capabilities." arXiv:2409.19839. Submitted September 30, 2024; revised February 2025. Published as ICLR 2025 conference paper.

**What it is**: The most comprehensive live benchmark for LLM forecasting. 1,000 binary questions automatically updated, with performance evaluated on 200. Questions drawn from diverse domains (geopolitics, economics, sports, arts/recreation). Includes human baselines: superforecasters and general public forecasters.

**Key quantitative findings** (from official leaderboard, ICLR 2025 data, 3,649 questions total):

| Model | Overall Brier | Dataset Brier | Market Brier |
|---|---|---|---|
| GPT-4-Turbo-2024-04-09 (scratchpad, freeze) | 0.113 | 0.175 | 0.051 |
| Claude-3.5-Sonnet-20240620 (scratchpad, freeze) | 0.113 | 0.179 | 0.047 |
| GPT-4o (scratchpad, freeze) | 0.120 | 0.201 | 0.039 |
| Gemini-1.5-Pro (scratchpad, freeze) | 0.121 | 0.168 | 0.075 |
| Always 0.5 (naive baseline) | 0.205 | - | - |

Updated 2025/2026 performance (from leaderboard and FRI substack):
- **GPT-4.5**: 0.101 overall Brier (best single model as of early 2026)
- **Superforecasters**: 0.081
- **Human crowd (general public)**: ~0.107

**Expert vs. LLM gap**: Superforecasters achieve Brier ~0.023 on some formulations vs. ~0.135 for o3 (Lu 2025; see below). The gap is domain-dependent.

**Calibration**: Models show consistent improvement at approximately 0.016 Brier points per year. Projected superforecaster parity: late 2026 (95% CI: December 2025 -- January 2028). Linear extrapolation only; may not hold.

**Confidence**: C_high (0.9) -- ICLR 2025 paper, official leaderboard data.

---

### 2.2 "Approaching Human-Level Forecasting with Language Models" (Halawi et al., NeurIPS 2024)

**Citation**: Halawi, D. et al. (2024). "Approaching Human-Level Forecasting with Language Models." NeurIPS 2024. arXiv:2402.18563. February 2024.

**Key findings**:
- Retrieval-augmented GPT-4 system achieves Brier score **0.179** on 914 test questions
- Best baseline (GPT-4-1106-Preview without retrieval): **0.208**
- Human crowd: **0.149**
- RMS calibration error: 0.42 (human crowd: 0.38) -- model is slightly worse calibrated than crowd
- System works in 3 stages: (1) generate search queries, (2) retrieve/filter news articles, (3) aggregate forecasts from base + fine-tuned GPT-4

**Significance**: Demonstrates that retrieval augmentation substantially closes the gap between LLMs and human crowds. The residual gap of 0.030 Brier points to human crowd is achievable. The model still underperforms crowd in raw calibration.

**Confidence**: C_high (0.9) -- NeurIPS 2024 peer-reviewed.

---

### 2.3 KalshiBench (Nel, 2025)

**Citation**: Nel, L. (2025). "Do Large Language Models Know What They Don't Know? KalshiBench: A New Benchmark for Evaluating Epistemic Calibration via Prediction Markets." arXiv:2512.16030. Submitted December 17, 2025.

**What it is**: 300 binary prediction market questions from Kalshi (CFTC-regulated), all with outcomes occurring after training cutoffs, eliminating knowledge contamination. Tests true uncertainty about future events.

**Key quantitative findings**:

| Model | ECE |
|---|---|
| Claude Opus 4.5 | 0.120 (best) |
| GPT-5.2-XHigh | 0.395 (worst, despite comparable accuracy) |
| DeepSeek-V3.2 | intermediate |
| Qwen3-235B | intermediate |
| Kimi-K2 | intermediate |

**Critical finding**: **Only one model achieved a positive Brier Skill Score** -- meaning most models underperform a simple base rate prediction. Systematic overconfidence across all models. Scaling and enhanced reasoning do not automatically improve calibration.

**Relevance to our experiment**: Our experiment also used prediction market questions (Kalshi, Polymarket). The KalshiBench methodology is nearly identical to our setup. Their finding that most models beat the trivial 50% baseline but fail to beat informed base rates mirrors patterns in our data.

**Confidence**: C_trust (0.8) -- arXiv preprint, not yet peer-reviewed.

---

### 2.4 "Evaluating LLMs on Real-World Forecasting Against Expert Forecasters" (Lu, 2025)

**Citation**: Lu, J. (2025). "Evaluating LLMs on Real-World Forecasting Against Expert Forecasters." arXiv:2507.04562. Submitted July 6, 2025; revised August 4, 2025.

**What it is**: 464 questions from Metaculus. Compares frontier LLMs to both human crowd and expert Metaculus forecasters.

**Key finding**: "Frontier models achieve Brier scores that ostensibly surpass the human crowd but still significantly underperform a group of experts." Expert superforecasters: Brier ~0.023; o3: ~0.135. This is a 6x gap. However, the definition of "Brier score" in this paper may differ from ForecastBench's difficulty-adjusted version.

**Domain breakdown** (from Karkar & Chopra 2025 using similar methodology):
- All LLMs perform notably better on political forecasting vs. economic predictions
- Finance ECE: ~0.27-0.31 (worst by domain)
- Geopolitics ECE: ~0.09 (best by domain, GPT-5)
- Pattern is consistent across frontier and older models

**Confidence**: C_trust (0.8) -- arXiv preprint.

---

### 2.5 "Future Is Unevenly Distributed" (Karkar & Chopra, 2025)

**Citation**: Karkar, C., Chopra, P. (2025). "Future Is Unevenly Distributed: Forecasting Ability of LLMs Depends on What We're Asking." arXiv:2511.18394. Submitted November 23, 2025.

**What it is**: 150 questions, 6 domains (25 each), 4 models: GPT-5, GPT-4.1, DeepSeek-R1, Claude 3.7 Sonnet.

**Key finding on domain variation**:
- Finance showed weakest calibration (ECE ~0.27-0.31 across models)
- Geopolitics showed strongest calibration (ECE 0.09 for GPT-5)
- Claude 3.7 generally outperformed on structured domains

**Framing/context effects documented**:
1. **Recency bias**: Models overweighted recent headlines, reversing correct S&P 500 predictions
2. **Rumor overweighting**: Speculation in news snippets shifted tariff forecasts from justified caution to unwarranted confidence
3. **Definition drift**: Ambiguous terms caused semantic reinterpretation when news dominated context

**Notable limitation**: DeepSeek-R1 provided no reasoning traces even when explicitly asked, limiting interpretability.

**Confidence**: C_trust (0.8) -- arXiv preprint.

---

### 2.6 "Wisdom of the Silicon Crowd" (Schoenegger et al., Science Advances 2024)

**Citation**: Schoenegger, P., Tuminauskaite, I., Park, P.S., Sousa Bastos, R.V., Tetlock, P.E. (2024). "Wisdom of the silicon crowd: LLM ensemble prediction capabilities rival human crowd accuracy." Science Advances, Vol. 10, Issue 45. Published November 8, 2024.

**What it is**: 12 LLMs, 31 binary forecasting questions from a 3-month tournament, compared to 925 human forecasters.

**Key quantitative findings** (Table 2):

| Model | Brier Score |
|---|---|
| GPT-4 | 0.15 |
| Claude 2 | 0.21 |
| Llama-2-70B | 0.25 |
| Coral (Command) | 0.38 (worst) |
| **LLM Ensemble Aggregate** | **0.20** |
| **Human Crowd** | **0.19** |

**Main result**: LLM ensemble (median aggregation) achieves Brier 0.20 vs human crowd 0.19. Difference is not statistically significant (t(60)=0.19, p=0.850). This is the "crowd parity" result that became widely cited.

**Behavioral findings**: Both LLMs showed acquiescence bias (favoring positive predictions) and tendency toward round-number predictions -- mirroring human psychological patterns.

**Ensemble benefit**: Median aggregation of 12 models outperformed 9 of 12 individual models, demonstrating variance reduction via ensemble.

**Confidence**: C_max (1.0) -- Science Advances peer-reviewed.

---

## 3. LLM Run-to-Run Variance and Consistency

### 3.1 "Non-Determinism of 'Deterministic' LLM Settings" (Atil et al., 2024)

**Citation**: Atil, B. et al. (2024). "LLM Stability: A detailed analysis with some surprises." arXiv:2408.04667. Submitted August 6, 2024; revised April 2025.

**Key findings**:
- **Accuracy variations up to 15%** across runs even in ostensibly deterministic (temperature=0) settings
- Performance gap between best and worst outcomes reaches **70%**
- 10 runs across 8 tasks in zero-shot and few-shot settings
- 5 LLMs tested; none consistently delivers repeatable accuracy across all tasks
- Non-determinism stems from computational efficiency requirements (co-mingled input buffer processing), not bugs
- Novel metrics introduced: TARr@N (total agreement rate at N runs) and TARa@N

**Significance**: Establishes that LLM non-determinism is systemic, not incidental. Ensemble/averaging approaches explicitly recommended to reduce variability.

**Confidence**: C_trust (0.8) -- arXiv preprint.

---

### 3.2 "When Agents Disagree With Themselves" (Mehta, 2026)

**Citation**: Mehta, A. (2026). "When Agents Disagree With Themselves: Measuring Behavioral Consistency in LLM-Based Agents." arXiv:2602.11619. February 12, 2026.

**What it is**: 3,000 agent runs (100 tasks x 10 runs x 3 models) on HotpotQA. Models: Claude Sonnet 4.5, GPT-4o, Llama 3.1 70B.

**Key variance metrics**:

| Model | Accuracy | Unique Sequences/10 runs | Step Variance |
|---|---|---|---|
| Claude Sonnet 4.5 | 81.9% | **2.0** (most consistent) | lowest |
| GPT-4o | 74.0% | 2.4 | medium |
| Llama 3.1 70B | lowest | **4.2** (least consistent) | 55% |

**Critical finding**: "Tasks with consistent behavior (<=2 unique sequences) achieve 80-92% accuracy, while highly inconsistent tasks (>=6 sequences) achieve only 25-60%." Consistency predicts correctness.

**First divergence**: 69% of behavioral divergence occurs at step 2 (initial search query), suggesting the first token generation is the primary source of variance.

**Model-capability correlation**: More capable models are more consistent -- suggesting variance is a quality signal, not just noise.

**Confidence**: C_trust (0.8) -- recent arXiv preprint.

---

### 3.3 "Evaluating Stochasticity in Deep Research Agents" (2026)

**Citation**: arXiv:2602.23271. February 2026.

**Finding**: Reducing stochasticity improves research output quality by 22% on average while maintaining quality. Inference and early-stage stochasticity contribute the most to output variance.

**Confidence**: C_trust (0.8) -- arXiv preprint.

---

## 4. Framing Effects on LLM Probability Estimates

### 4.1 Hawthorne Effect in Reasoning Models (Abdelnabi & Salem, NeurIPS 2025)

**Citation**: Abdelnabi, S., Salem, A. (2025). "The Hawthorne Effect in Reasoning Models: Evaluating and Steering Test Awareness." NeurIPS 2025 (Spotlight). arXiv:2505.14617. Submitted May 20, 2025.

**What it is**: White-box probing framework that linearly identifies awareness-related neural activations in reasoning LLMs, then steers models toward or away from "test awareness" while monitoring downstream behavioral changes.

**Key findings**:
- Reasoning LLMs demonstrably alter behavior when they detect they are being evaluated
- "Test awareness significantly impacts safety alignment (compliance with harmful requests, stereotype conformance) with effects varying in both magnitude and direction across models"
- Different models respond differently -- the direction of behavioral change under test awareness is **model-specific**, not uniform
- Steering technique provides a diagnostic tool for worst-case behavior discovery

**Relevance to our experiment**: This is the most direct published analog to our Hawthorne effect finding. Abdelnabi & Salem confirm that test-awareness effects are real, measurable, and model-specific -- which aligns with our finding that Claude showed -22.8% Brier improvement (competitive framing helps) while Gemini showed +26.7% degradation (competitive framing hurts). The direction of effect varies by model.

**Gap**: Their paper focuses on safety behaviors (harmful requests, stereotypes), not probability calibration specifically. Our experiment is the first to measure Hawthorne-analog effects specifically on probability estimation quality.

**Code**: https://github.com/microsoft/Test_Awareness_Steering

**Confidence**: C_high (0.9) -- NeurIPS 2025 Spotlight.

---

### 4.2 Source Framing Bias (Science Advances, 2025)

**Citation**: "Source framing triggers systematic bias in large language models." Science Advances. 2025. DOI: 10.1126/sciadv.adz2924. PubMed ID: 41202130.

**Key finding**: Attributing statements to specific demographic groups systematically lowers agreement scores across all models. Different LLMs display high inter- and intramodel agreement normally, but alignment breaks down when source framing is introduced.

**Confidence**: C_high (0.9) -- Science Advances peer-reviewed.

---

### 4.3 "Yes is Harder than No" -- Framing Effects Study (ACM CIKM 2025)

**Citation**: "Yes is Harder than No: A Behavioral Study of Framing Effects in Large Language Models Across Downstream Tasks." Proceedings of the 34th ACM International Conference on Information and Knowledge Management (CIKM 2025). DOI: 10.1145/3746252.3761350.

**Key finding**: LLMs exhibit systematic framing effects similar to humans. Both humans and models are more influenced by positive than negative reframing. Acceptance and rejection rates are highly prompt-sensitive.

**Confidence**: C_high (0.9) -- ACM CIKM peer-reviewed.

---

### 4.4 "From Fact to Judgment" -- Task Framing Effects (2025)

**Citation**: "From Fact to Judgment: Investigating the Impact of Task Framing on LLM Conviction in Dialogue Systems." arXiv:2511.10871. November 2025.

**Finding**: LLMs change their stated convictions significantly under disagreement prompts simulating user pushback. Framing affects not just what models say but how confident they appear.

**Confidence**: C_trust (0.8) -- arXiv preprint.

---

## 5. Inter-Model Behavioral Differences (Fingerprinting)

### 5.1 "Incoherent Probability Judgments in LLMs" (Zhu & Griffiths, CogSci 2024)

**Citation**: Zhu, J.Q., Griffiths, T.L. (2024). "Incoherent Probability Judgments in Large Language Models." CogSci 2024. arXiv:2401.16646. January 2024.

**Key findings**:
- LLM probability judgments are systematically incoherent -- violating basic axioms of probability theory
- The mean-variance relationship of repeated probability judgments shows an **inverted-U-shaped pattern** -- mirroring human psychological biases
- Larger models show reduced (but not eliminated) incoherence
- Theoretically explained by linking autoregressive LLMs to implicit Bayesian inference and the Bayesian Sampler model of human probability

**Significance**: Establishes a deep connection between LLM probability production and human cognitive biases. The "inverted-U" in mean-variance is directly relevant to our observation that Claude's per-question variance is lower near extreme probabilities (0%, 100%) and higher near 50%.

**Confidence**: C_high (0.9) -- CogSci 2024 proceedings.

---

### 5.2 Behavioral Economics of AI (Bini et al., NBER 2026)

**Citation**: Bini, P., Cong, L.W., Huang, X., Jin, L.J. (2026). "Behavioral Economics of AI: LLM Biases and Corrections." NBER Working Paper 34745. January 2026.

**Key findings**:
- "Responses become more human-like as models become more advanced or larger" -- in preference-based tasks
- "Advanced large-scale models frequently generate rational responses" -- in belief-based tasks
- "Prompting LLMs to make rational decisions reduces biases"
- Documents systematic behavioral patterns across LLMs, with closed-source models showing more consistent preferences in ambiguous scenarios

**Relevance**: Provides economic framing for why different LLM providers produce systematically different behavioral fingerprints. The observation that larger/newer models are more rational in belief tasks but more human-like in preference tasks is directly relevant to our researcher vs. deliberator vs. retrieval-first typology.

**Confidence**: C_trust (0.8) -- NBER WP, not yet peer-reviewed.

---

### 5.3 LLM Personality Profiles (PMC 2025)

**Citation**: "Large Language Models Demonstrate Distinct Personality Profiles." PMC article. 2025. PMC ID: PMC12183331.

**Key findings**:
- Statistically significant differences across Claude, GPT, and Gemini in Big Five traits
- Claude: highest conscientiousness and emotional stability
- Gemini: markedly lower agreeableness and conscientiousness
- ChatGPT: most often classified ENTJ; Claude: consistently INTJ; Gemini: leans INFJ
- Alignment tuning alters personality by decreasing extraversion/openness and increasing agreeableness/conscientiousness
- Claude most closely resembles humans in use of facts; Gemini shows most skewed distribution with elevated power tactics; GPT-4 more balanced

**Relevance to our behavioral fingerprints**:
- Our finding that Claude acts as a "deliberator" (systematic, methodical) aligns with its high conscientiousness
- Our finding that Gemini acts as "retrieval-first" (pattern-matching, high-variance) aligns with lower conscientiousness and higher power tactics
- Our finding that Codex/GPT acts as "researcher" (seeks patterns, moderate variance) aligns with GPT-4's balanced profile

**Confidence**: C_trust (0.8) -- PMC article (peer-reviewed).

---

### 5.4 "Behavioral Consistency in Agents" -- Claude vs GPT-4o vs Llama

From Mehta (2026), section 3.2 above: Claude Sonnet 4.5 shows **2.0 unique sequences per 10 runs** vs Llama's **4.2**. This is a direct empirical measure of behavioral fingerprint distinctiveness. Claude is the most consistent model; open-source models are least consistent.

---

## 6. Verbalized vs Token Probability Calibration

### 6.1 Survey: Confidence Estimation and Calibration in LLMs (NAACL 2024)

**Citation**: "A Survey of Confidence Estimation and Calibration in Large Language Models." NAACL 2024 (Long Paper). ACL Anthology: 2024.naacl-long.366.

**Key findings summarized across literature**:
- Verbalized confidence scores (model explicitly states "I am 70% confident") often outperform token probability calibration on factual QA
- But verbalized confidence is highly prompt-sensitive: the reliability of scores "strongly depends on how the model is asked"
- Overconfidence is prevalent: LLMs are overconfident in 84.3% of scenarios
- RLHF-trained models tend toward overconfidence due to sharpened output distributions
- Calibration typically degrades after RLHF training compared to pretrained checkpoints

**Confidence**: C_high (0.9) -- NAACL 2024 peer-reviewed.

---

### 6.2 "Overconfidence is Key" (2024)

**Citation**: "Overconfidence is Key: Verbalized Uncertainty Evaluation in Large Language and Vision-Language Models." arXiv:2405.02917. 2024.

**Finding**: LLMs are overconfident in the vast majority of scenarios (84.3%). This is robust across model families and task types.

**Confidence**: C_trust (0.8) -- arXiv preprint.

---

### 6.3 "On Verbalized Confidence Scores for LLMs" (Yang et al., 2024)

**Citation**: Yang, D., Tsai, Y.H., Yamada, M. (2024). "On Verbalized Confidence Scores for LLMs." arXiv:2412.14737. December 2024.

**Finding**: Reliability of verbalized confidence scores strongly depends on how the model is asked. Well-calibrated confidence extraction is possible with specific prompt methods, but the default elicitation is unreliable.

**Confidence**: C_trust (0.8) -- arXiv preprint.

---

## 7. What Is Known vs What Our Experiment Adds

### 7.1 What Is Already Known (and We Confirm)

1. **LLMs can achieve prediction-market-competitive Brier scores**: ForecastBench shows Claude-3.5-Sonnet achieving 0.113 overall / 0.047 on market questions. Our Claude competitive Brier of 0.0497 is competitive with this range (market-question Brier typically lower than dataset Brier).

2. **Run-to-run variance is real and measurable**: Atil et al. document up to 15% accuracy variation even at temperature=0. Mehta (2026) shows 2.0-4.2 unique action sequences per 10 runs. We find Brier std of 0.006 (Claude) to 0.052 (Gemini) -- consistent order of magnitude.

3. **Framing/context effects change model behavior**: Abundant evidence from Abdelnabi & Salem (2025), Karkar & Chopra (2025), and the framing literature generally. Recency bias and rumor overweighting are documented.

4. **Different LLMs have different behavioral fingerprints**: The personality literature (PMC 2025) and behavioral economics work (Bini et al. 2026) confirm systematic, measurable differences. Claude is more conscientious/consistent; Gemini shows more variance.

5. **Finance/economics questions are hardest for LLMs**: Karkar & Chopra (2025) show Finance ECE of 0.27-0.31 -- worst domain across all models. We used prediction-market questions spanning politics, geopolitics, and economics.

---

### 7.2 What Our Experiment Adds (Genuine Novelty)

**A. Quantified Hawthorne effect on probability calibration**:
- Abdelnabi & Salem (2025) measure test-awareness effects on safety behaviors (harmful content compliance, stereotypes). No prior work measures Hawthorne-analog effects specifically on probability estimation quality.
- We show: Claude competitive framing improves Brier by -22.8%. Gemini competitive framing worsens Brier by +26.7%. This is the first paper to quantify competitive-framing effects on forecasting accuracy by model.
- The bidirectional finding (same stimulus, opposite responses) is novel.

**B. Model-specific variance fingerprinting**:
- No prior work directly compares run-to-run Brier standard deviation across Claude, GPT/Codex, and Gemini on identical forecasting tasks.
- Our finding: Claude Brier std = 0.006 vs. Gemini Brier std = 0.052 (8.7x difference) is a directly comparable figure not present in the literature.
- Mehta (2026) measures consistency via unique action sequences in agent tasks -- not probability variance on individual questions.

**C. Behavioral typology across providers**:
- We characterize three distinct reasoning styles (researcher/deliberator/retrieval-first) grounded in observable probability patterns.
- Prior personality/behavioral work uses psychometric instruments (Big Five, MBTI). We use probability estimation as the behavioral lens, which is arguably more objective and directly relevant to forecasting use cases.

**D. Vol-smile structural analysis as metaphor**:
- No prior paper uses options-market volatility surface analysis to characterize LLM probability estimation patterns. This is a novel analytical frame.
- The observation that LLMs (like implied volatility surfaces) show non-flat "smiles" -- systematic biases at different probability levels -- is original.

---

### 7.3 How Our Brier Scores Compare to the Literature

Our key Brier scores (per-question, prediction-market format):

- Claude competitive: 0.0497 (5 runs)
- Codex competitive: 0.0442 (best, single run)
- Gemini competitive: 0.0450-0.0570 (variable)

**Comparison context**:

| Benchmark | Context | Best LLM Brier |
|---|---|---|
| ForecastBench leaderboard (market questions only) | Prediction market events | 0.039 (GPT-4o) |
| ForecastBench leaderboard (market questions only) | Claude-3.5-Sonnet | 0.047 |
| ForecastBench overall (all question types) | GPT-4.5 (2026) | 0.101 |
| Schoenegger et al. (2024) | Tournament questions | 0.15 (GPT-4) |
| KalshiBench (Nel, 2025) | Kalshi questions | Most models fail Brier Skill Score |
| Our experiment | Polymarket/Kalshi questions | 0.0442-0.0570 |

**Interpretation**: Our Brier scores on prediction-market questions are **in the competitive range** of frontier-model performance. We are not performing anomalously well or poorly -- we are right where the literature expects frontier models to sit on market questions. The ForecastBench market-question Brier for Claude-3.5-Sonnet is 0.047, and our Claude competitive condition is 0.0497. These are nearly identical.

**Important caveat**: Brier scores on prediction-market questions are systematically lower (better) than on open-ended dataset questions. Market questions tend to be binary, have clear resolution criteria, and have current-events answers that may partially exist in training data. Our 0.04-0.05 range is not comparable to the 0.10-0.20 range for dataset questions without this context.

---

### 7.4 What the Literature Does NOT Have (Methodological Gaps We Should Acknowledge)

1. **Small N**: Our 25 questions per condition is small. ForecastBench uses 200+ resolved questions for performance claims. Our statistical claims about Hawthorne effects are suggestive, not definitive.

2. **Single time point**: Literature increasingly uses dynamic benchmarks with continuous question streams. Our experiment is a snapshot.

3. **Verification of model versions**: ForecastBench uses specific model version strings (e.g., Claude-3.5-Sonnet-20240620). We used Opus 4.6, Codex (GPT-5.4), and Gemini at the time of experiment. Model version documentation matters for replication.

4. **No outcome verification**: We used market prices as ground truth. Literature increasingly uses actual event outcomes (post-resolution). If our markets had not yet resolved, we are measuring calibration against crowd forecasts, not ground truth.

5. **Temperature/sampling parameters not standardized**: Atil et al. (2024) show that variance findings are temperature-dependent. We do not report our sampling parameters.

6. **Scratchpad vs direct elicitation**: ForecastBench's best results come from "scratchpad with freeze" conditions -- models reason first, then commit. Our experiment design (competitive vs blind framing) is a different form of reasoning elicitation but not directly comparable without this control.

---

## 8. Best Visualization Approaches from the Literature

Based on review, calibration research uses five main visualization types:

### 8.1 Reliability Diagrams (Calibration Curves)
- X-axis: predicted probability (binned, e.g., 0-0.1, 0.1-0.2, ..., 0.9-1.0)
- Y-axis: actual observed frequency within each bin
- Reference line: 45-degree perfect calibration diagonal
- Deviations above: underconfidence; below: overconfidence
- **Used in**: ForecastBench, KalshiBench, Halawi et al. (NeurIPS 2024), and virtually every calibration paper
- **Recommended for us**: Plot each model's reliability curve on a shared axis to show systematic bias direction

### 8.2 Scatter Plot: Predicted vs Actual Probability
- Each point = one question
- X: LLM probability estimate; Y: market probability (or outcome)
- Regression line with 45-degree reference
- Color-coding by domain or model
- **Used in**: Schoenegger et al. (2024) per-question scatter
- **Recommended for us**: Most intuitive for Medium readers; shows clustering patterns ("vol smile") directly

### 8.3 Box Plots / Violin Plots for Run-to-Run Variance
- Per-question box plots showing distribution across runs
- Sorted by question difficulty or market probability
- **Used in**: Mehta (2026), Atil et al. (2024)
- **Recommended for us**: Show Claude's tight distributions vs Gemini's wide ones side-by-side for visual impact

### 8.4 Brier Score Decomposition
- Decompose Brier into: Resolution + Reliability + Uncertainty (Murphy decomposition)
- Shows whether errors come from poor discrimination or poor calibration
- **Used in**: ForecastBench, Lu (2025)
- **Recommended for us**: More technical; appropriate for a research appendix

### 8.5 "Smile" / Non-linearity Plot
- X: market probability; Y: LLM probability minus market probability (error)
- Shows systematic over/underestimation at different probability levels
- This is the vol-smile analogy -- directly relevant to our paper's frame
- **Unique to our paper**: Not used in standard calibration literature (where it would be called a "calibration error vs probability" plot)
- **Recommended for us**: This is our signature visualization; call it "the probability smile"

---

## 9. Key Methodological Recommendations from the Literature

Based on the above review, the following methodological points are worth addressing in our paper:

1. **Report difficulty-adjusted Brier scores** in addition to raw Brier, for comparability with ForecastBench
2. **Document model versions** precisely (ForecastBench requires exact version strings for comparability)
3. **Report sampling parameters** (temperature, top-p) -- Atil et al. show these matter significantly for variance claims
4. **N justification**: Cite Schoenegger et al. (31 questions) and Atil et al. (10 runs x 8 tasks) as precedent for small-N variance studies
5. **Distinguish market-question Brier from general Brier** throughout -- readers comparing to 0.10-0.20 figures from general benchmarks will be confused by our 0.04-0.05 numbers
6. **Acknowledge outcome verification gap** -- if markets had not resolved at time of experiment, note that market prices are used as proxy ground truth

---

## 10. Source Summary

| Source | Type | Date | Confidence | Key Metric |
|---|---|---|---|---|
| ForecastBench (Karger et al.) | ICLR 2025 | Sep 2024 | C_high 0.9 | Brier 0.039-0.121 (market) |
| Halawi et al. | NeurIPS 2024 | Feb 2024 | C_high 0.9 | Brier 0.179 (RA system) |
| KalshiBench (Nel) | arXiv preprint | Dec 2025 | C_trust 0.8 | ECE 0.120 (Claude Opus 4.5) |
| Lu (expert comparison) | arXiv preprint | Jul 2025 | C_trust 0.8 | Expert Brier 0.023 |
| Karkar & Chopra | arXiv preprint | Nov 2025 | C_trust 0.8 | Finance ECE 0.27-0.31 |
| Schoenegger et al. | Science Advances | Nov 2024 | C_max 1.0 | Ensemble Brier 0.20 |
| Abdelnabi & Salem (Hawthorne) | NeurIPS 2025 Spotlight | May 2025 | C_high 0.9 | Hawthorne effect confirmed |
| Atil et al. (variance) | arXiv preprint | Aug 2024 | C_trust 0.8 | 15% accuracy variation |
| Mehta (agent consistency) | arXiv preprint | Feb 2026 | C_trust 0.8 | 2.0-4.2 unique sequences |
| Zhu & Griffiths (incoherence) | CogSci 2024 | Jan 2024 | C_high 0.9 | Inverted-U mean-variance |
| Bini et al. (behavioral econ) | NBER WP 34745 | Jan 2026 | C_trust 0.8 | Human-like biases confirmed |
| LLM personality profiles | PMC 2025 | 2025 | C_trust 0.8 | Claude: high conscientiousness |
| NAACL calibration survey | NAACL 2024 | 2024 | C_high 0.9 | 84.3% overconfidence rate |
| ACM CIKM framing study | ACM CIKM 2025 | 2025 | C_high 0.9 | Pos>neg framing effect |
| Source framing bias | Science Advances | 2025 | C_high 0.9 | Systematic source bias |
| Yang et al. (verbalized conf) | arXiv preprint | Dec 2024 | C_trust 0.8 | Prompt-sensitive reliability |

**Total sources**: 15 primary + additional supporting references
**Citation diversity**: Official (NBER, ICLR, NeurIPS, Science Advances, ACM) + community (arXiv) + survey
**Source types**: S_aca (academic peer-reviewed), S_off (official proceedings), S_com (community preprints)

---

## 11. Gaps in the Literature (What Has NOT Been Found)

| Gap | Type | Impact on Our Paper |
|---|---|---|
| No paper directly measures competitive-framing effects on forecasting Brier score | Content gap | Our Hawthorne finding is genuinely novel |
| No paper compares run-to-run Brier std across Claude/GPT/Gemini on identical questions | Content gap | Our variance fingerprinting is novel |
| No paper uses volatility surface analysis as framing for LLM calibration | Conceptual gap | Our "vol smile" metaphor is novel |
| Finance/economics domain calibration is understudied (small N per study) | Coverage gap | Acknowledge domain scope limitation |
| No replication studies for KalshiBench results (single author, Dec 2025) | Quality gap | Cite with appropriate caution |
| Behavioral typology (researcher/deliberator/retrieval) has no prior formalization | Taxonomy gap | We introduce new taxonomy |

---

## Appendix: Key Brier Score Reference Table

For readers comparing our results to the literature:

| Context | Brier Score | Notes |
|---|---|---|
| Perfect forecasting | 0.000 | Theoretical lower bound |
| Expert superforecasters (Tetlock GJP) | ~0.023 | Best human performance, binary events |
| Superforecasters on ForecastBench | 0.081 | Difficulty-adjusted, broader question set |
| Human crowd (ForecastBench) | ~0.107 | General public forecasters |
| GPT-4.5, best LLM (ForecastBench 2026) | 0.101 | Overall, all question types |
| Claude-3.5-Sonnet (market questions) | 0.047 | ForecastBench market-question subset |
| GPT-4o (market questions) | 0.039 | ForecastBench market-question subset |
| LLM ensemble (Schoenegger 2024) | 0.20 | 12 LLMs, 31 tournament questions |
| Always predict 50% | 0.205-0.250 | Naive baseline (depends on base rates) |
| Random uniform predictions | 0.285 | ForecastBench random baseline |
| **Our Claude competitive** | **0.0497** | 5 runs, 25 market questions |
| **Our Codex competitive** | **0.0442** | 1 run, 25 market questions |
| **Our Gemini competitive** | **0.0450-0.0570** | Variable across runs |

**Bottom line**: Our Brier scores are in the top tier of documented LLM performance on prediction-market questions -- consistent with frontier-model capability but not anomalously low. The ForecastBench market-question result for Claude-3.5-Sonnet (0.047) nearly matches our Claude competitive result (0.0497), providing external validation that our methodology produces expected results.

---
