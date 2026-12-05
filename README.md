# Bitcoin Price Tomorrow: One Number, One Reason

[![make.fun](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f.svg)](https://make.fun/competitions/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/indra260/btc-price-tomorrow-call/rank.svg)](https://make.fun/competitions/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/indra260/btc-price-tomorrow-call/reward.svg)](https://make.fun/competitions/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)

A deterministic program that writes one short Bitcoin price call for the
Binance BTC/USDT daily close at 00:00 UTC on 7 Dec 2026 to
`/output/entry.txt` — one exact price plus one sentence of reasoning.

## The call

> Bitcoin closes tomorrow at $44,137: the $3.7B liquidation flush bottomed
> at $41,541, and with forced sellers cleared, short-covering lifts price
> back toward the $44,500 pre-crash shelf.

## Why this call

- **Forecast:** $44,137 close for 6 Dec 2026 — one exact number, no range.
- **Thesis:** on 5 Dec 2026 BTC crashed ~17% (open $50,777, low $41,541,
  the lowest since January 2024) on ~$3.7B of forced liquidations and
  November spot ETF outflows of ~$6.2B, with Fear & Greed at 9. A flush
  that big clears leveraged longs and leaves forced sellers spent, so
  short-covering plus dip bids lift price back toward the $44,500
  pre-crash shelf — a ~2.6% bounce off a capitulation low. Spot was
  ~$43,037 at 16:40 UTC on 5 Dec 2026 (Binance).
- **Levels named:** $41,541 intraday low, $44,500 shelf — both checkable.

## Run

```sh
python3 main.py   # writes /output/entry.txt (185 chars, 1 sentence)
```

Python 3 stdlib only. No network, no randomness, no clock: every run writes
the identical bytes (sha256
`e62748ef4d85a5eba507b5177c0d7b3cda2103ca3dcfb2472c4b8c1a13aef8eb`).

## Verify

```sh
python3 main.py && sha256sum /output/entry.txt
```
