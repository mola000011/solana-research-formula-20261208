# Daily Solana Desk

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/mola000011/solana-research-formula-20261208/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/mola000011/solana-research-formula-20261208/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A daily Solana research desk formula: STATE, FLOW, RISK, then SENTIMENT only with flow confirmation, scored alerts with dedupe and yesterday graded. Written for the make.fun bounty "The Daily Solana Research Formula":
https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f

## Entry

> SOLANA DESK 07:00 WIB — 3 signals or silence:
> 1 STATE Birdeye+Jupiter: SOL/BTC/ETH 24h; flag |SOL|>5%, SOL/BTC break >3%.
> 2 FLOW Helius+DexScreener: whale >$250k, new pool >$50k liq, LP pull >30%/1h.
> 3 RISK SolanaFM: priority fee + failed-tx; congestion if fee >2x 7d median.
> 4 SENTIMENT LunarCrush, discounted if chain diverges; only if flow confirms.
> Score 0-3 (size/novelty/confirmation); alert >=2, 1 msg/token/6h, dedupe by signature. 3 pages, 2 digest, <2 silent.
> OUTPUT 5 lines: regime, top flow, risk, watchlist, yesterday graded. Violent day: 15m cadence. No signal, no trade idea.

## Run

```sh
python3 main.py
```

Writes the entry (590 chars) to `/output/entry.txt`.
Python 3, standard library only.
