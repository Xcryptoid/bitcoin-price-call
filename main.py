#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single 280-character-max forecast to /output/entry.txt:
one specific BTC/USD price for 21:00 WIB (14:00 UTC) on 5 December 2026,
plus the reasoning behind that number.

Stdlib only. No network, no files read from outside this repository.

Verification (2026-12-04, fresh build session):
- Live anchor: BTC ~$52,100-$52,900 on 4 Dec 2026 (CoinGecko/CoinGlass),
  after the 3 Dec flush to $50,903, lowest since August 2024.
- main.py run verified: /output/entry.txt holds exactly FORECAST, 272 chars.
"""

import os
import sys

MAX_CHARS = 280

FORECAST = (
    "BTC $54,200 at 21:00 WIB 5 Dec. After the 3 Dec flush to $50,903 "
    "(-12% on the US quantum warning, $2B+ liquidations), buyers defend "
    "the $52,860 realised price and $50k; the bounce retests broken "
    "support at $53,000-$54,000. A close below $50,903 breaks it, "
    "opening $48,000."
)


def main() -> int:
    if len(FORECAST) > MAX_CHARS:
        print(
            f"ERROR: forecast is {len(FORECAST)} chars, "
            f"over the {MAX_CHARS}-char limit",
            file=sys.stderr,
        )
        return 1
    if not FORECAST.strip():
        print("ERROR: forecast is empty", file=sys.stderr)
        return 1

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(FORECAST)

    print(FORECAST)
    print(f"chars: {len(FORECAST)}")
    print(f"wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
