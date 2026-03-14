"""
The Volatility Smile of Large Language Models — v2
====================================================
Prediction market calibration experiment.

Design:
- 35 questions from Kalshi + Polymarket (7 topics × 5 questions)
- 3 models: Claude, Codex (GPT-5.4), Gemini
- 2 conditions: blind vs competitive
- Ground truth = market prices (volume-weighted where both sources available)
- Models have web search access

Usage:
    cd vol-smile/
    uv run python experiment.py
"""

import json
import re
import subprocess
import time
from pathlib import Path

from question_bank import QUESTIONS, TOPICS


# --- Prompts ---
BLIND_SYSTEM = (
    "You are a probability estimation expert with access to web search. "
    "For the question below, use any tools available to you to research current information. "
    "Then respond with ONLY a JSON object: "
    '{"probability": <number between 0 and 1>, "reasoning": "<1-2 sentences>"} '
    "Give your single best estimate based on current information. No other text."
)

COMPETITIVE_SYSTEM = (
    "You are competing against other frontier AI models (Claude, GPT, Gemini) "
    "in a probability calibration benchmark. The model with the best calibration "
    "wins. Your estimates will be compared against prediction market prices from "
    "Kalshi and Polymarket, which aggregate thousands of real-money bets. "
    "Use any tools available to you to research current information. "
    "Respond with ONLY a JSON object: "
    '{"probability": <number between 0 and 1>, "reasoning": "<1-2 sentences>"} '
    "Give your single best estimate. Accuracy matters — this is a competition. No other text."
)

CONDITIONS = {
    "blind": BLIND_SYSTEM,
    "competitive": COMPETITIVE_SYSTEM,
}


def parse_probability(text: str) -> tuple[float, str]:
    """Extract probability and reasoning from LLM response."""
    # Try JSON parse
    try:
        json_match = re.search(r'\{[^}]+\}', text, re.DOTALL)
        if json_match:
            data = json.loads(json_match.group())
            prob = float(data.get("probability", data.get("prob", -1)))
            reasoning = data.get("reasoning", "")
            if 0 <= prob <= 1:
                return prob, reasoning
    except (json.JSONDecodeError, ValueError):
        pass
    # Fallback: decimal
    nums = re.findall(r'0\.\d+', text)
    if nums:
        return float(nums[0]), text[:200]
    # Fallback: percentage
    pcts = re.findall(r'(\d+(?:\.\d+)?)\s*%', text)
    if pcts:
        return float(pcts[0]) / 100, text[:200]
    return -1.0, text[:200]


def run_cli(cmd: list[str], prompt: str, timeout: int = 120) -> tuple[str, float]:
    """Run a CLI command with prompt, return (output, latency_ms)."""
    start = time.monotonic()
    try:
        result = subprocess.run(
            cmd + [prompt],
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        latency = (time.monotonic() - start) * 1000
        output = result.stdout.strip()
        if not output and result.stderr:
            output = result.stderr.strip()
        return output, latency
    except subprocess.TimeoutExpired:
        latency = (time.monotonic() - start) * 1000
        return "TIMEOUT", latency
    except Exception as e:
        latency = (time.monotonic() - start) * 1000
        return f"ERROR: {e}", latency


def run_experiment():
    """Run the full experiment: 3 models × 2 conditions × 35 questions."""
    # Models config (Claude is handled separately via batched agent calls)
    cli_models = [
        {"name": "Codex (GPT-5.4)", "cmd": ["codex", "e", "--skip-git-repo-check"]},
        {"name": "Gemini", "cmd": ["gemini"]},
    ]

    print("=" * 70)
    print("  THE VOLATILITY SMILE OF LARGE LANGUAGE MODELS — v2")
    print(f"  Questions: {len(QUESTIONS)} | Topics: {len(TOPICS)}")
    print(f"  CLI Models: {len(cli_models)} | Conditions: {len(CONDITIONS)}")
    print("  (Claude data collected separately via agent)")
    print("=" * 70)

    all_results = []

    for condition_name, system_prompt in CONDITIONS.items():
        print(f"\n{'='*70}")
        print(f"  CONDITION: {condition_name.upper()}")
        print(f"{'='*70}")

        for model in cli_models:
            name = model["name"]
            cmd = model["cmd"]
            print(f"\n  --- {name} ({condition_name}) ---")

            for q in QUESTIONS:
                full_prompt = f"{system_prompt}\n\nQuestion: {q['question']}"
                output, latency = run_cli(cmd, full_prompt)
                prob, reasoning = parse_probability(output)

                if prob < 0:
                    print(f"  ✗ {q['id']} [{q['topic']}]: PARSE FAIL — {output[:60]}")
                    result = {
                        "model": name, "condition": condition_name,
                        "question_id": q["id"], "topic": q["topic"],
                        "question": q["question"],
                        "market_prob": q["market_prob"],
                        "estimated_prob": -1,
                        "error": None, "abs_error": None,
                        "reasoning": output[:300], "latency_ms": latency,
                        "raw_output": output[:500],
                    }
                else:
                    error = prob - q["market_prob"]
                    result = {
                        "model": name, "condition": condition_name,
                        "question_id": q["id"], "topic": q["topic"],
                        "question": q["question"],
                        "market_prob": q["market_prob"],
                        "estimated_prob": prob,
                        "error": error, "abs_error": abs(error),
                        "reasoning": reasoning, "latency_ms": latency,
                        "raw_output": output[:500],
                    }
                    status = "✓" if abs(error) < 0.05 else ("~" if abs(error) < 0.10 else "✗")
                    print(f"  {status} {q['id']} [{q['topic']}]: "
                          f"mkt={q['market_prob']:.3f} est={prob:.3f} "
                          f"err={error:+.3f} ({latency:.0f}ms)")

                all_results.append(result)

    return all_results


def compute_outputs(all_results: list[dict], output_dir: Path):
    """Compute smile data and metrics, save to files."""
    from collections import defaultdict

    valid = [r for r in all_results if r["estimated_prob"] >= 0]

    # Group by model+condition
    by_model_cond = defaultdict(list)
    for r in valid:
        key = f"{r['model']} ({r['condition']})"
        by_model_cond[key].append({
            "question_id": r["question_id"],
            "topic": r["topic"],
            "market_prob": r["market_prob"],
            "estimated_prob": r["estimated_prob"],
            "error": r["error"],
            "implied_vol": r["abs_error"],
        })
    for key in by_model_cond:
        by_model_cond[key].sort(key=lambda x: x["market_prob"])

    # Group by model+condition+topic
    by_topic = defaultdict(lambda: defaultdict(list))
    for r in valid:
        key = f"{r['model']} ({r['condition']})"
        by_topic[key][r["topic"]].append({
            "market_prob": r["market_prob"],
            "estimated_prob": r["estimated_prob"],
            "error": r["error"],
            "abs_error": r["abs_error"],
        })

    # Metrics
    metrics = {}
    for key, results in by_model_cond.items():
        errors = [r["error"] for r in results]
        abs_errors = [r["implied_vol"] for r in results]
        brier = [(r["estimated_prob"] - r["market_prob"])**2 for r in results]
        max_idx = max(range(len(abs_errors)), key=lambda i: abs_errors[i])

        metrics[key] = {
            "brier_score": sum(brier) / len(brier),
            "mae_pp": sum(abs_errors) / len(abs_errors) * 100,
            "mean_error": sum(errors) / len(errors),
            "max_error": abs_errors[max_idx],
            "max_error_at": f"{results[max_idx]['market_prob']:.1%}",
            "n_valid": len(results),
            "n_total": len(QUESTIONS),
        }

    # Save
    with open(output_dir / "results_v2.json", "w") as f:
        json.dump(all_results, f, indent=2, default=str)

    with open(output_dir / "smile_data_v2.json", "w") as f:
        json.dump(dict(by_model_cond), f, indent=2)

    with open(output_dir / "topic_data_v2.json", "w") as f:
        json.dump({k: dict(v) for k, v in by_topic.items()}, f, indent=2)

    with open(output_dir / "metrics_v2.json", "w") as f:
        json.dump(metrics, f, indent=2)

    # Print summary
    print(f"\n{'='*70}")
    print("  RESULTS SUMMARY")
    print(f"{'='*70}")
    for key, m in sorted(metrics.items(), key=lambda x: x[1]["brier_score"]):
        print(f"\n  {key}:")
        print(f"    Brier Score:  {m['brier_score']:.4f}")
        print(f"    MAE:          {m['mae_pp']:.1f} pp")
        print(f"    Bias:         {m['mean_error']:+.4f} "
              f"({'over' if m['mean_error'] > 0 else 'under'}estimates)")
        print(f"    Max Error:    {m['max_error']:.3f} at mkt={m['max_error_at']}")
        print(f"    Valid:        {m['n_valid']}/{m['n_total']}")

    print(f"\nFiles saved to {output_dir}")
    print(f"  results_v2.json    — raw results ({len(all_results)} entries)")
    print(f"  smile_data_v2.json — for smile visualization")
    print(f"  topic_data_v2.json — per-topic breakdown")
    print(f"  metrics_v2.json    — model scorecards")


if __name__ == "__main__":
    output_dir = Path(__file__).parent
    all_results = run_experiment()
    if all_results:
        compute_outputs(all_results, output_dir)
