#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Deterministic program that writes one short Bitcoin price call for the
Binance BTC/USDT daily close at 00:00 UTC on 7 Dec 2026 (the day after the
entry deadline of 6 Dec 2026 16:05 UTC) to /output/entry.txt.

The call is built from the verified market snapshot of 5 Dec 2026 ~23:40 WIB
(16:40 UTC): BTC ~$43,037 on Binance, down ~17% on the day after opening
$50,777 and flushing to an intraday low of $41,541 — the lowest since
January 2024 — on ~$3.7B of forced liquidations across crypto derivatives
(510k traders liquidated) and November spot ETF outflows of ~$6.2B.
Fear & Greed printed 9 (extreme fear). Dec 4 closed $45,500.

Thesis: a $3.7B liquidation flush clears leveraged longs and leaves forced
sellers spent, so short-covering plus dip bids lift price back toward the
$44,500 pre-crash shelf — a ~2.6% bounce off a capitulation low, not a
trend reversal.

Verified 5 Dec 2026: the entry is 185 characters, one sentence, and every
run writes the same bytes.

Stdlib only, no network, no randomness, no time dependence: the same bytes
are written on every run.
"""

import os

ENTRY = (
    "Bitcoin closes tomorrow at $44,137: the $3.7B liquidation flush "
    "bottomed at $41,541, and with forced sellers cleared, short-covering "
    "lifts price back toward the $44,500 pre-crash shelf."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"entry length {len(text)} outside 1-280 chars")
    # The brief wants one price plus one sentence of reasoning; this is one.
    sentences = [s for s in text.split(". ") if s.strip()]
    if len(sentences) != 1:
        raise SystemExit(f"entry has {len(sentences)} sentences, want 1")
    if text.count("$") < 3:
        raise SystemExit("entry must name the call price and its levels")
    if not text.startswith("Bitcoin closes tomorrow at $44,137"):
        raise SystemExit("entry must open with the single call price")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
