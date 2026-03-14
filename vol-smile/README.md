# The Volatility Surface of Large Language Models

Prediction market calibration experiment measuring accuracy, variance, and behavioral fingerprints across three frontier AI models.

## Key Results

| Model | Best Brier | MAE (pp) | Bias (pp) | Variance (Brier std) |
|-------|-----------|----------|-----------|---------------------|
| Codex GPT-5.4 | 0.0442 | 12.9 | -2.0 | 0.007 |
| Claude Opus 4.6 | 0.0497 | 12.5 | -1.7 | 0.006 |
| Gemini 3.1 Pro* | 0.0899 | 22.2 | -13.6 | 0.052 |

*Gemini genuine runs only (4/10 runs copied market prices verbatim, excluded)

**Novel findings:**
1. Error vs. probability traces a U-shaped "smile" analogous to options implied volatility
2. Competitive framing produces opposite effects by model: Claude -22.8% Brier, Gemini +5.6%
3. Run-to-run variance on identical prompts reaches 57pp (Claude on BTC question)
4. Weather questions are 3-4x harder than politics for reasoning-first models

## Article

Open `article.html` in any browser. It is fully standalone (loads Chart.js from CDN) and designed for GitHub Pages.

## Reproduce

The experiment requires CLI access to the three models:
- **Claude**: Collected via agent tool calls (see data for raw estimates)
- **Codex**: `codex e --skip-git-repo-check "<prompt>"`
- **Gemini**: `gemini "<prompt>"`

```bash
cd vol-smile/
python experiment.py
```

Note: `experiment.py` runs Codex and Gemini via CLI subprocess. Claude data was collected separately through agent-mode tool calls and is provided in `data/claude_all_runs.json`.

## Data

| File | Description |
|------|-------------|
| `data/claude_all_runs.json` | Claude 5 runs x 2 conditions, per-question probabilities |
| `data/codex_all_runs.json` | Codex 5 runs x 2 conditions, per-question probabilities |
| `data/gemini_runs/*.txt` | Raw Gemini CLI output (10 runs, includes contaminated ones) |
| `data/polymarket_markets.json` | Source Polymarket market data |
| `data/kalshi_markets.json` | Source Kalshi market data |
| `data/full_statistical_analysis.json` | Complete statistical analysis with per-question breakdowns |
| `question_bank.py` | 35 questions with market prices and metadata |

## Question Design

35 binary questions across 7 topics (5 per topic), selected to span the probability spectrum from ~1% to ~93%:

- **Politics**: Democratic nomination, midterms, Senate races
- **Geopolitics**: China/Taiwan, Iran, Israel/Lebanon
- **Economics**: Oil prices, Fed rates, GDP, tariffs
- **Crypto**: Bitcoin price levels, MetaMask token
- **Sports**: NBA playoffs, golf, MVP
- **Science/Tech**: SpaceX launches, AI model rankings, aliens
- **Weather**: Temperature forecasts, CPI inflation

Ground truth: Kalshi + Polymarket prices (volume-weighted average where both platforms cover the same event). Data pulled March 13, 2026.

## Analysis

- `analysis/chart_analysis.md` -- Chart specifications and deep statistical analysis
- `analysis/literature_review.md` -- Literature context (15 primary sources, ForecastBench/KalshiBench/NeurIPS comparisons)

## Citation

```
HaiyangLi. "The Volatility Surface of Large Language Models."
khive-research, March 2026. https://github.com/khive-ai/khive-research
```

## License

Data and analysis: CC BY 4.0. Code: MIT.
