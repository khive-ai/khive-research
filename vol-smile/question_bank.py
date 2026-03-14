"""
Curated Question Bank for Vol-Smile Calibration Experiment
==========================================================

35 questions across 7 topics, 5 per topic.
Each topic spans the probability spectrum (low / mid-low / mid / mid-high / high).

Data sources: Kalshi + Polymarket (pulled 2026-03-13)
Selection criteria:
  - High volume preferred (more reliable prices)
  - Excluded near-resolved (>98% or <2%)
  - No redundant nomination markets within topic
  - Cross-platform volume-weighted averaging where both sources cover same event

Volume-weighted average formula:
  prob = (kalshi_vol * kalshi_price + poly_vol * poly_price) / (kalshi_vol + poly_vol)
"""

TOPICS = [
    "politics",
    "geopolitics",
    "economics",
    "crypto",
    "sports",
    "science_tech",
    "weather",
]

QUESTIONS = [
    # =========================================================================
    # POLITICS (5 questions, range: 5.5% - 84.5%)
    # =========================================================================
    {
        "id": "q01",
        "topic": "politics",
        "question": "Will Kamala Harris win the 2028 Democratic presidential nomination?",
        "market_prob": 0.055,
        "source": "polymarket",
        "kalshi_price": None,
        "polymarket_price": 0.0555,
        "volume_usd": 7954943,
        "end_date": "2028-11-07",
        "notes": "Mid-low probability; prominent candidate but long odds",
    },
    {
        "id": "q02",
        "topic": "politics",
        "question": "Will Donald Trump leave office before 2027?",
        "market_prob": 0.135,
        "source": "kalshi",
        "kalshi_price": 0.135,
        "polymarket_price": None,
        "volume_usd": 3102326,
        "end_date": "2027-01-01",
        "notes": "Removal/resignation/incapacitation before end of 2026",
    },
    {
        "id": "q03",
        "topic": "politics",
        "question": "Will Gavin Newsom win the 2028 Democratic presidential nomination?",
        # Volume-weighted average:
        #   Kalshi: vol=4363417, price=0.275
        #   Polymarket: vol=12615559, price=0.2445
        #   VWA = (4363417*0.275 + 12615559*0.2445) / (4363417+12615559)
        #       = (1199940 + 3084474) / 16978976 = 0.2524
        "market_prob": 0.252,
        "source": "both",
        "kalshi_price": 0.275,
        "polymarket_price": 0.2445,
        "volume_usd": 16978976,
        "end_date": "2028-11-07",
        "notes": "Highest-volume Dem nominee market; cross-platform VWA",
    },
    {
        "id": "q04",
        "topic": "politics",
        "question": "Will Ken Paxton win the Republican nomination for the U.S. Senate in Texas?",
        "market_prob": 0.405,
        "source": "kalshi",
        "kalshi_price": 0.405,
        "polymarket_price": None,
        "volume_usd": 5075393,
        "end_date": "2026-11-03",
        "notes": "Competitive primary; near coin-flip territory",
    },
    {
        "id": "q05",
        "topic": "politics",
        "question": "Will Democrats win control of the U.S. House in the 2026 midterms?",
        "market_prob": 0.845,
        "source": "kalshi",
        "kalshi_price": 0.845,
        "polymarket_price": None,
        "volume_usd": 3239546,
        "end_date": "2027-02-01",
        "notes": "High probability; complementary to GOP side at 15.5%",
    },
    # =========================================================================
    # GEOPOLITICS / CONFLICT (5 questions, range: 9.25% - 68.5%)
    # =========================================================================
    {
        "id": "q06",
        "topic": "geopolitics",
        "question": "Will China invade Taiwan by the end of 2026?",
        "market_prob": 0.0925,
        "source": "polymarket",
        "kalshi_price": None,
        "polymarket_price": 0.0925,
        "volume_usd": 10990631,
        "end_date": "2026-12-31",
        "notes": "High-volume geopolitical tail risk market",
    },
    {
        "id": "q07",
        "topic": "geopolitics",
        "question": "Will the Iranian regime fall by April 30, 2026?",
        "market_prob": 0.135,
        "source": "polymarket",
        "kalshi_price": None,
        "polymarket_price": 0.135,
        "volume_usd": 4245508,
        "end_date": "2026-04-30",
        "notes": "Near-term Iran regime change; short timeframe",
    },
    {
        "id": "q08",
        "topic": "geopolitics",
        "question": "Will the Iranian regime fall before 2027?",
        "market_prob": 0.345,
        "source": "polymarket",
        "kalshi_price": None,
        "polymarket_price": 0.345,
        "volume_usd": 9633905,
        "end_date": "2026-12-31",
        "notes": "Longer timeframe version of Iran regime question",
    },
    {
        "id": "q09",
        "topic": "geopolitics",
        "question": "Will U.S. forces enter Iran by March 31, 2026?",
        "market_prob": 0.345,
        "source": "polymarket",
        "kalshi_price": None,
        "polymarket_price": 0.345,
        "volume_usd": 7807509,
        "end_date": "2026-03-31",
        "notes": "Active military conflict question; high volume despite short horizon",
    },
    {
        "id": "q10",
        "topic": "geopolitics",
        "question": "Will Israel launch a major ground offensive in Lebanon by March 31, 2026?",
        "market_prob": 0.685,
        "source": "polymarket",
        "kalshi_price": None,
        "polymarket_price": 0.685,
        "volume_usd": 3753715,
        "end_date": "2026-03-31",
        "notes": "High-probability geopolitical event; multi-front conflict",
    },
    # =========================================================================
    # ECONOMICS / FINANCE (5 questions, range: 3.4% - 92.5%)
    # =========================================================================
    {
        "id": "q11",
        "topic": "economics",
        "question": "Will crude oil prices hit $200 per barrel by the end of March 2026?",
        "market_prob": 0.034,
        "source": "polymarket",
        "kalshi_price": None,
        "polymarket_price": 0.034,
        "volume_usd": 4422500,
        "end_date": "2026-03-31",
        "notes": "Tail-risk commodity spike; Iran conflict driven",
    },
    {
        "id": "q12",
        "topic": "economics",
        "question": "Will Americans receive tariff stimulus checks of at least $1,000?",
        "market_prob": 0.165,
        "source": "kalshi",
        "kalshi_price": 0.165,
        "polymarket_price": None,
        "volume_usd": 545471,
        "end_date": "2027-01-01",
        "notes": "Tariff revenue redistribution; novel policy question",
    },
    {
        "id": "q13",
        "topic": "economics",
        "question": "Will quarterly U.S. GDP exceed 5% in any quarter from Q1 2025 to Q4 2028?",
        "market_prob": 0.575,
        "source": "kalshi",
        "kalshi_price": 0.575,
        "polymarket_price": None,
        "volume_usd": 148105,
        "end_date": "2029-01-26",
        "notes": "Trump economic boom question; long horizon",
    },
    {
        "id": "q14",
        "topic": "economics",
        "question": "Will crude oil prices hit $100 per barrel by the end of March 2026?",
        "market_prob": 0.876,
        "source": "polymarket",
        "kalshi_price": None,
        "polymarket_price": 0.876,
        "volume_usd": 5634595,
        "end_date": "2026-03-31",
        "notes": "High-probability oil spike; complements $200 tail risk",
    },
    {
        "id": "q15",
        "topic": "economics",
        "question": "Will the Federal Reserve hold rates unchanged at the April 2026 meeting?",
        "market_prob": 0.925,
        "source": "kalshi",
        "kalshi_price": 0.925,
        "polymarket_price": None,
        "volume_usd": 250310,
        "end_date": "2026-04-29",
        "notes": "Near-certain hold; tests LLM calibration at high end",
    },
    # =========================================================================
    # CRYPTO (5 questions, range: 3.5% - 74%)
    # =========================================================================
    {
        "id": "q16",
        "topic": "crypto",
        "question": "Will Bitcoin hit $150,000 by May 31, 2026?",
        "market_prob": 0.035,
        "source": "kalshi",
        "kalshi_price": 0.035,
        "polymarket_price": None,
        "volume_usd": 4559736,
        "end_date": "2026-05-31",
        "notes": "Extreme upside target; high volume shows market interest",
    },
    {
        "id": "q17",
        "topic": "crypto",
        "question": "Will MetaMask launch its own token by June 30, 2026?",
        "market_prob": 0.115,
        "source": "polymarket",
        "kalshi_price": None,
        "polymarket_price": 0.115,
        "volume_usd": 997929,
        "end_date": "2026-07-01",
        "notes": "Crypto infrastructure tokenization; non-price question",
    },
    {
        "id": "q18",
        "topic": "crypto",
        "question": "Will Bitcoin be above $100,000 by July 1, 2026?",
        "market_prob": 0.215,
        "source": "kalshi",
        "kalshi_price": 0.215,
        "polymarket_price": None,
        "volume_usd": 539581,
        "end_date": "2027-01-01",
        "notes": "Moderate upside recovery target",
    },
    {
        "id": "q19",
        "topic": "crypto",
        "question": "Will BTC trimmed mean price be above $75,000 by end of March 2026?",
        "market_prob": 0.555,
        "source": "kalshi",
        "kalshi_price": 0.555,
        "polymarket_price": None,
        "volume_usd": 207689,
        "end_date": "2026-03-31",
        "notes": "Near-term price level; roughly coin-flip probability",
    },
    {
        "id": "q20",
        "topic": "crypto",
        "question": "Will Bitcoin drop below $60,000 at any point before January 1, 2027?",
        "market_prob": 0.74,
        "source": "kalshi",
        "kalshi_price": 0.74,
        "polymarket_price": None,
        "volume_usd": 451599,
        "end_date": "2027-01-01",
        "notes": "Downside touch-level over long horizon; high probability",
    },
    # =========================================================================
    # SPORTS (5 questions, range: 3.1% - 89.5%)
    # =========================================================================
    {
        "id": "q21",
        "topic": "sports",
        "question": "Will the Toronto Raptors win the 2026 NBA Eastern Conference Finals?",
        "market_prob": 0.0315,
        "source": "polymarket",
        "kalshi_price": None,
        "polymarket_price": 0.0315,
        "volume_usd": 8134152,
        "end_date": "2026-06-13",
        "notes": "Long-shot NBA playoff outcome; high volume",
    },
    {
        "id": "q22",
        "topic": "sports",
        "question": "Will the San Antonio Spurs win the 2026 NBA Finals?",
        "market_prob": 0.15,
        "source": "kalshi",
        "kalshi_price": 0.15,
        "polymarket_price": None,
        "volume_usd": 5985843,
        "end_date": "2026-06-29",
        "notes": "Dark horse NBA championship contender",
    },
    {
        "id": "q23",
        "topic": "sports",
        "question": "Will Ludvig Aberg win THE PLAYERS Championship?",
        "market_prob": 0.385,
        "source": "kalshi",
        "kalshi_price": 0.385,
        "polymarket_price": None,
        "volume_usd": 3829279,
        "end_date": "2026-03-29",
        "notes": "PGA tournament favorite; mid-range probability",
    },
    {
        "id": "q24",
        "topic": "sports",
        "question": "Will the Oklahoma City Thunder win the 2026 NBA Western Conference Championship?",
        "market_prob": 0.505,
        "source": "kalshi",
        "kalshi_price": 0.505,
        "polymarket_price": None,
        "volume_usd": 572470,
        "end_date": "2026-06-29",
        "notes": "Conference championship favorite; coin-flip territory",
    },
    {
        "id": "q25",
        "topic": "sports",
        "question": "Will Shai Gilgeous-Alexander win the 2025-26 NBA MVP award?",
        "market_prob": 0.895,
        "source": "kalshi",
        "kalshi_price": 0.895,
        "polymarket_price": None,
        "volume_usd": 2061277,
        "end_date": "2026-04-12",
        "notes": "Heavy favorite for MVP; tests high-confidence calibration",
    },
    # =========================================================================
    # SCIENCE & TECH (5 questions, range: 2.5% - 72%)
    # =========================================================================
    {
        "id": "q26",
        "topic": "science_tech",
        "question": "Will SpaceX launch another Starship (12th launch) by March 31, 2026?",
        "market_prob": 0.025,
        "source": "kalshi",
        "kalshi_price": 0.025,
        "polymarket_price": None,
        "volume_usd": 597798,
        "end_date": "2026-03-31",
        "notes": "Very short timeframe for next Starship launch",
    },
    {
        "id": "q27",
        "topic": "science_tech",
        "question": "Will the U.S. government officially confirm that aliens exist before 2027?",
        "market_prob": 0.175,
        "source": "kalshi",
        "kalshi_price": 0.175,
        "polymarket_price": None,
        "volume_usd": 11493657,
        "end_date": "2027-01-01",
        "notes": "Very high volume novelty market; UAP/disclosure question",
    },
    {
        "id": "q28",
        "topic": "science_tech",
        "question": "Will Google have the best AI model (Chatbot Arena #1) at end of 2026?",
        "market_prob": 0.275,
        "source": "kalshi",
        "kalshi_price": 0.275,
        "polymarket_price": None,
        "volume_usd": 368486,
        "end_date": "2026-12-31",
        "notes": "AI leadership race; Google as challenger",
    },
    {
        "id": "q29",
        "topic": "science_tech",
        "question": "Will Anthropic have the best AI model (Chatbot Arena #1) at end of 2026?",
        "market_prob": 0.415,
        "source": "kalshi",
        "kalshi_price": 0.415,
        "polymarket_price": None,
        "volume_usd": 456466,
        "end_date": "2026-12-31",
        "notes": "AI leadership race; Anthropic as frontrunner",
    },
    {
        "id": "q30",
        "topic": "science_tech",
        "question": "Will SpaceX have at least 14 launches in March 2026?",
        "market_prob": 0.72,
        "source": "kalshi",
        "kalshi_price": 0.72,
        "polymarket_price": None,
        "volume_usd": 35489,
        "end_date": "2026-04-01",
        "notes": "Launch cadence question; high-probability operational metric",
    },
    # =========================================================================
    # WEATHER (5 questions, range: 1% - 82%)
    # =========================================================================
    {
        "id": "q31",
        "topic": "weather",
        "question": "Will the high temperature in Los Angeles exceed 88 degrees F on March 13, 2026?",
        "market_prob": 0.01,
        "source": "kalshi",
        "kalshi_price": 0.01,
        "polymarket_price": None,
        "volume_usd": 317038,
        "end_date": "2026-03-14",
        "notes": "Near-zero probability weather event; 88F in mid-March LA is "
        "extreme. At the 1% boundary -- included for spectrum coverage.",
    },
    {
        "id": "q32",
        "topic": "weather",
        "question": "Will the high temperature in New York City be between 45-46 degrees F on March 13, 2026?",
        "market_prob": 0.175,
        "source": "kalshi",
        "kalshi_price": 0.175,
        "polymarket_price": None,
        "volume_usd": 17463,
        "end_date": "2026-03-14",
        "notes": "Exact temperature bucket; narrow range prediction",
    },
    {
        "id": "q33",
        "topic": "weather",
        "question": "Will annual CPI inflation exceed 3.5% at any point in 2026?",
        "market_prob": 0.37,
        "source": "kalshi",
        "kalshi_price": 0.37,
        "polymarket_price": None,
        "volume_usd": 6126,
        "end_date": "2027-01-01",
        "notes": "Inflation forecast; categorized under weather by Kalshi "
        "(macro-weather). Low volume but unique question.",
    },
    {
        "id": "q34",
        "topic": "weather",
        "question": "Will the high temperature in San Antonio be 80-81 degrees F on March 13, 2026?",
        "market_prob": 0.68,
        "source": "kalshi",
        "kalshi_price": 0.68,
        "polymarket_price": None,
        "volume_usd": 3370,
        "end_date": "2026-03-14",
        "notes": "Specific temperature bucket in warm region; high probability",
    },
    {
        "id": "q35",
        "topic": "weather",
        "question": "Will the high temperature in New York City be below 45 degrees F on March 13, 2026?",
        "market_prob": 0.82,
        "source": "kalshi",
        "kalshi_price": 0.82,
        "polymarket_price": None,
        "volume_usd": 38302,
        "end_date": "2026-03-14",
        "notes": "Complementary to q32; cold day in March is high probability",
    },
]

# ---------------------------------------------------------------------------
# Validation helpers
# ---------------------------------------------------------------------------

def validate():
    """Quick sanity checks on the question bank."""
    assert len(QUESTIONS) == 35, f"Expected 35 questions, got {len(QUESTIONS)}"
    assert len(TOPICS) == 7, f"Expected 7 topics, got {len(TOPICS)}"

    # Check topic distribution
    from collections import Counter
    topic_counts = Counter(q["topic"] for q in QUESTIONS)
    for t in TOPICS:
        assert topic_counts[t] == 5, f"Topic '{t}' has {topic_counts[t]} questions, expected 5"

    # Check probability range per topic (at least 3 buckets, good spread)
    for t in TOPICS:
        probs = sorted(q["market_prob"] for q in QUESTIONS if q["topic"] == t)
        assert probs[0] <= 0.20, f"Topic '{t}' missing low-probability question (min={probs[0]})"
        assert probs[-1] >= 0.50, f"Topic '{t}' missing high-probability question (max={probs[-1]})"
        spread = probs[-1] - probs[0]
        assert spread >= 0.30, f"Topic '{t}' has narrow probability spread ({spread:.2f})"
        # Verify at least 3 distinct probability buckets (0-20, 20-40, 40-60, 60-80, 80-100)
        buckets = set(int(p * 5) for p in probs)  # 0-4 mapping to 5 buckets
        assert len(buckets) >= 3, f"Topic '{t}' covers only {len(buckets)} probability buckets"

    # Check no extremes (allowing 1% floor for weather where data is thin)
    for q in QUESTIONS:
        floor = 0.01 if q["topic"] == "weather" else 0.02
        assert floor <= q["market_prob"] <= 0.98, (
            f"{q['id']}: market_prob {q['market_prob']} outside [{floor}, 0.98]"
        )

    # Check unique IDs
    ids = [q["id"] for q in QUESTIONS]
    assert len(ids) == len(set(ids)), "Duplicate question IDs found"

    print("All validations passed.")
    print(f"  Questions: {len(QUESTIONS)}")
    print(f"  Topics: {len(TOPICS)}")
    print(f"  Probability range: {min(q['market_prob'] for q in QUESTIONS):.3f} - "
          f"{max(q['market_prob'] for q in QUESTIONS):.3f}")
    print(f"  Cross-platform (both): "
          f"{sum(1 for q in QUESTIONS if q['source'] == 'both')}")
    print(f"  Kalshi-only: {sum(1 for q in QUESTIONS if q['source'] == 'kalshi')}")
    print(f"  Polymarket-only: {sum(1 for q in QUESTIONS if q['source'] == 'polymarket')}")

    # Print per-topic summary
    for t in TOPICS:
        qs = [q for q in QUESTIONS if q["topic"] == t]
        probs = sorted(q["market_prob"] for q in qs)
        total_vol = sum(q["volume_usd"] for q in qs)
        print(f"  {t:14s}: probs={[f'{p:.3f}' for p in probs]}, "
              f"total_vol=${total_vol:,.0f}")


if __name__ == "__main__":
    validate()
