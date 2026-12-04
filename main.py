#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — close of 6 Dec 2026.

Writes one short forecast (<=280 chars) to /output/entry.txt.

Forecast built 4 Dec 2026 ~07:40 WIB from live prices re-fetched at build
time (CoinGecko: $53,068; 24h range $50,923-$59,558, -10.33% in 24h,
-12.45% in 7d, -31.95% in 30d, $118.6B volume; Coinbase spot $53,031):
a -10% capitulation flush to $50,923 on record volume, then a reclaim of
$53,000, so the call is a relief drift toward $55,000 by the 6 Dec close,
with $51,000 as the falsifier level.
"""

import os

TEXT = (
    "Bitcoin closes 6 Dec at $54,800. After a -10% flush to $50,923 on "
    "$118B volume, BTC reclaimed $53,000 \u2014 forced sellers are spent, "
    "so a relief drift halfway back toward the $59,500 high is the path "
    "of least resistance. Wrong if $51,000 breaks on volume; then "
    "$48,000 opens."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
