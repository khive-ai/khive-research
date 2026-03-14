# khive-research

Empirical studies on LLM behavior, calibration, and decision-making under uncertainty.

Each directory is a self-contained study with data, code, and a standalone article.

## Studies

### [The Volatility Surface of Large Language Models](vol-smile/)

Three frontier models (Claude Opus 4.6, Codex GPT-5.4, Gemini 3.1 Pro) estimated probabilities for 35 prediction market questions across 7 topics. Five independent runs per model per condition (blind vs. competitive framing) produced 1,050 estimates. The error curve, plotted against market probability, traces a U-shape that mirrors the volatility smile from options pricing.

Key findings:
- All models compress probabilities toward 20-40%, underestimating relative to markets
- Competitive framing improves Claude by 22.8% (Brier) but worsens Gemini by 5.6%
- Run-to-run variance on the same question ranges up to 57 percentage points
- Weather questions produce 3-4x the error of political questions across all models

**[Read the article](vol-smile/article.html)** | **[Study details](vol-smile/)**

---

*HaiyangLi / [khive.ai](https://khive.ai)*
