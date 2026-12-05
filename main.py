#!/usr/bin/env python3
"""Rapid BTC Call Sprint — one committed Bitcoin price call.

Writes a single line (1-160 chars) calling where Bitcoin goes next to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (or ``./entry.txt`` when the variable
is unset).

The call, grounded in fresh prices on Dec 5, 2026 (~01:00 UTC):
  BTC ~$44,700-45,300, down ~15% on the day from a $53,047 previous
  close, intraday low $42,000, below $46,000 for the first time since
  2024 and below the symbolic $50,000 level — worst week since the
  FTX collapse (Nov 2022), on $73-96B of 24h volume. Drivers: fears
  over the encryption protecting crypto as AI grows more powerful,
  year-end pressure, ~$5.7B of ETF outflows.
  Read: a vertical -15% capitulation day into fresh two-year lows on
  panic-level volume leaves Bitcoin deeply oversold; panic lows snap
  back first, so the next leg is a relief bounce toward the broken
  $50,000 level rather than a straight continuation.
"""

import argparse
import os
import sys

CALL = (
    "Bitcoin snaps back to $50,000 by tonight: a -15% capitulation day "
    "to $42,000 on record $95B volume leaves it deeply oversold, and panic "
    "lows snap back first."
)


def resolve_output_path(explicit=None):
    """Return the path entry.txt should be written to."""
    if explicit:
        return explicit
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    return os.path.join(out_dir, "entry.txt")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the Bitcoin price call to entry.txt."
    )
    parser.add_argument("--output", default=None,
                        help="explicit path for entry.txt")
    args = parser.parse_args(argv)

    text = CALL.strip()
    if not 1 <= len(text) <= 160:
        print(f"call is {len(text)} chars, must be 1-160", file=sys.stderr)
        return 1
    if "\n" in text:
        print("call must be a single line", file=sys.stderr)
        return 1

    path = resolve_output_path(args.output)
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")

    print(f"wrote {len(text)} chars to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
