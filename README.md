# Rapid BTC Call Sprint

[![make.fun](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8.svg)](https://make.fun/competitions/u-anii-rapid-btc-call-sprint-5befcdb8)
[![rank](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/janiyabautista613/rapid-btc-call-sprint/rank.svg)](https://make.fun/competitions/u-anii-rapid-btc-call-sprint-5befcdb8)
[![reward](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/janiyabautista613/rapid-btc-call-sprint/reward.svg)](https://make.fun/competitions/u-anii-rapid-btc-call-sprint-5befcdb8)

A single rapid Bitcoin price call for the make.fun bounty
`u-anii-rapid-btc-call-sprint-5befcdb8` ($2, 3 paid places, Dec 5, 2026).

## The call (grounded in fresh prices, Dec 5, 2026 ~00:25 UTC)

- **BTC ~$45,311** (Binance BTC/USDT via Finnhub, 00:25 UTC Dec 5) — down
  about 14.6% on the day from a $53,043 previous close.
- Dec 4 close $52,190; Dec 3 close $52,853; Dec 2 close $58,935 — a
  three-day slide from ~$59.7k that accelerated into a capitulation leg.
- BTC fell below $46,000 for the first time since 2024 and below the
  symbolic $50,000 level, its worst week since the FTX collapse in
  Nov 2022 (CoinDesk, WSJ, Dec 4–5).
- Reported drivers: concerns over the encryption protecting crypto as AI
  grows more powerful, plus year-end pressure with ETF outflows around
  $5.7B; 24h volume $73–83B — panic-level turnover.
- Read: after a vertical -14% day into fresh 2-year lows on huge volume,
  the next leg is a relief bounce toward the broken $50,000 level rather
  than a straight continuation — capitulation spikes of this size on
  record volume typically see a sharp mean-reversion snap before any
  resumption. The entry (`main.py`) states the exact target price and
  the one-line case.

## Entry

- `main.py` — stdlib-only entrypoint; writes the price call to the
  output path (prefers the `MAKEFUN_OUTPUT_DIR` env var) plus
  `entry.txt`.
- `LICENSE` — MIT.
- `.makefun/owner.json` — payout wallet.
