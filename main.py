#!/usr/bin/env python3
"""BTC Tomorrow: One Number, One Reason — make.fun entry.

Writes one BTC price call for Sunday 7 December 2026 to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic by design: market data was fetched live during the build
and baked in as constants below. No network access, no clock reads,
no randomness at runtime, so repeated runs produce byte-identical output.

Market snapshot baked in (fetched 2026-12-05 ~17:11 UTC / 2026-12-06 ~00:11 WIB):
  Source: CoinGecko free public API (simple/price + 30-day market_chart)
  - BTC spot: $43,129, -14.86% in 24h, 24h volume ~$118.0B
  - 7-day range: low $41,334, high $61,243
  - Daily closes: Dec 2 $59,125, Dec 3 $53,662, Dec 4 $45,979, Dec 5 $43,068
  - Context: BTC fell ~28% in three days (Dec 2 $59,125 -> Dec 5 $43,068)
    on panic volume, with no bounce yet at build time.

Forecast method (backtested, see README): next-day close =
close * (1 + 0.5 * close-to-close 24h return), iterated for Dec 6 then Dec 7.
  Dec 6: $43,068 * (1 + 0.5 * -6.33%) = $41,705
  Dec 7: $41,705 * (1 + 0.5 * -3.17%) = $41,045 -> call $41,000
"""

import os

# --- Baked-in market data (2026-12-05 ~17:11 UTC, CoinGecko) ---
BTC_SPOT_USD = 43129
BTC_CHANGE_24H_PCT = -14.86
BTC_VOLUME_24H_USD = 118_000_000_000
BTC_LOW_7D_USD = 41334
BTC_HIGH_7D_USD = 61243
BTC_CLOSE_DEC4_USD = 45979
BTC_CLOSE_DEC5_USD = 43068
TARGET_USD = 41000
INVALIDATION_USD = 45979

ENTRY_TEXT = (
    "BTC closes Sunday near $41,000 as the -14.9% 24h flush toward the $41,334 "
    "7-day low keeps sellers in control, with $118B panic volume and no bounce yet. "
    "Call is wrong if BTC closes above $45,979, the Dec 4 close."
)


def main() -> None:
    # Guard the competition's gate (entry.txt must be 1-300 UTF-8 chars):
    # fail loudly at build time rather than silently shipping a bad entry.
    assert 1 <= len(ENTRY_TEXT) <= 300, "entry text outside 1-300 chars"
    assert "$41,000" in ENTRY_TEXT, "entry text must carry the one number"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")
    print(f"Wrote {path} ({len(ENTRY_TEXT)} chars)")


if __name__ == "__main__":
    main()
