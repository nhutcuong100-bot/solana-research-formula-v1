#!/usr/bin/env python3
"""V1 THRESHOLD-GATE entry for The Daily Solana Research Formula.

Writes one workflow-formula text (1-600 chars) to /output/entry.txt.
No network access needed at runtime.
"""

import os

TEXT = (
    "Daily Solana research loop, 07:00 UTC: 1) Pull SOL price from CoinGecko, "
    "DEX volume via Jupiter, on-chain flows via Helius webhook. 2) Score each "
    "signal 0-100; alert only when 2+ signals agree past thresholds: SOL ±5% "
    "in 24h, DEX volume +30% vs 7-day median, whale inflow >$1M. 3) Route: "
    "CRITICAL (3 signals) -> PagerDuty + Telegram; WATCH (2 signals) -> Slack "
    "digest at 18:00. 4) Dedup: same signal+asset suppressed 6h in Redis. "
    "5) Guardrails: 429 -> backoff 60s, retry 3x; missing feed -> last good "
    "value, flag STALE; daily cost cap $5; any exception pages on-call, logs "
    "to Datadog."
)


def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= 600, f"text length {len(text)} out of gate"
    assert text.strip(), "text must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
