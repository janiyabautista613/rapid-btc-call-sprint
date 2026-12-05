#!/usr/bin/env python3
"""Rapid BTC Call Sprint — one committed Bitcoin price call.

Writes a single line (<=160 chars) calling where Bitcoin goes next to
/output/entry.txt (or MAKEFUN_OUTPUT_DIR/entry.txt when set).

The call, grounded in fresh prices on Dec 5, 2026 (~00:30 UTC):
  BTC ~$45,300 (Binance BTC/USDT), down ~14.6% on the day from a
  $53,043 previous close, intraday low $42,000, below $46,000 for the
  first time since 2024 and below the symbolic $50,000 level — worst
  week since the FTX collapse (Nov 2022), on $73-83B of 24h volume.
  Drivers: fears over the encryption protecting crypto as AI grows,
  year-end pressure, ~$5.7B of ETF outflows.
  Read: after a vertical -14% capitulation day into fresh two-year
  lows on panic-level volume, the next leg is a relief bounce back
  toward the broken $50,000 level, not a straight continuation —
  capitulation spikes of this size on record volume snap back first.
"""

import os
import sys

CALL = (
    "Bitcoin snaps back to $50,000 by tonight: a -14% capitulation day "
    "to $42,000 on record volume leaves it deeply oversold, and panic "
    "lows snap back first."
)


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    text = CALL.strip()
    if not (1 <= len(text) <= 160):
        print(f"call is {len(text)} chars, must be 1-160", file=sys.stderr)
        return 1
    if "\n" in text:
        print("call must be a single line", file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
