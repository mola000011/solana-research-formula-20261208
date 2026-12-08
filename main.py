#!/usr/bin/env python3
"""Solana Desk — entry for the make.fun bounty "The Daily Solana Research Formula".

Writes the entry text to /output/entry.txt (590 chars).
Stdlib only.
"""
import os

LINES = (
    'SOLANA DESK 07:00 WIB — 3 signals or silence:',
    '1 STATE Birdeye+Jupiter: SOL/BTC/ETH 24h; flag |SOL|>5%, SOL/BTC break >3%.',
    '2 FLOW Helius+DexScreener: whale >$250k, new pool >$50k liq, LP pull >30%/1h.',
    '3 RISK SolanaFM: priority fee + failed-tx; congestion if fee >2x 7d median.',
    '4 SENTIMENT LunarCrush, discounted if chain diverges; only if flow confirms.',
    'Score 0-3 (size/novelty/confirmation); alert >=2, 1 msg/token/6h, dedupe by signature. 3 pages, 2 digest, <2 silent.',
    'OUTPUT 5 lines: regime, top flow, risk, watchlist, yesterday graded. Violent day: 15m cadence. No signal, no trade idea.',
)
ENTRY = "\n".join(LINES)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
