#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3 — the liquidation-exhaustion long.

Writes a single 576-character forecast to /output/entry.txt. One clear view:
ETH reclaims $1,450 tomorrow because the Dec 5 flush was forced selling
($600M+ liquidations into a quantum-scare headline the NSA/CISA themselves
said poses no immediate threat), not a verdict on Ethereum. Forced sellers
are spent, spot stepped in at the $1,243 lows, RSI printed near 23, and the
visible magnet overhead is $1,411 — the price that retakes the No. 2
market-cap rank from Tether. Invalidation is a daily close below the $1,312
pivot: fresh forced selling, not a bounce.
"""

import os
import sys

ENTRY = (
    "ETH reclaims $1,450 tomorrow. The Dec 5 flush to $1,243 was forced "
    "selling, not a verdict on Ethereum: over $600M of leveraged longs "
    "liquidated into a quantum-scare headline that the NSA and CISA "
    "themselves said poses no immediate threat. Forced sellers are spent "
    "\u2014 spot buyers stepped in at the lows, RSI printed near 23, and "
    "ETH is already 5% off midnight. The magnet overhead is $1,411, the "
    "price that retakes the No. 2 market-cap rank from Tether, and shorts "
    "cover into it. Wrong if ETH closes the day below the $1,312 pivot: "
    "that means fresh forced selling, not a bounce."
)

OUTPUT_PATH = "/output/entry.txt"


def self_check(entry: str) -> None:
    """Fail loudly if the forecast breaks any competition gate."""
    if not entry or not entry.strip():
        raise ValueError("entry is blank")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single block of text")
    if not 1 <= len(entry) <= 600:
        raise ValueError(f"entry is {len(entry)} chars, must be 1-600")
    if "  " in entry:
        raise ValueError("entry has a double space (check the split literal)")
    if "$1,450" not in entry:
        raise ValueError("entry must name the price target")
    if "$1,312" not in entry:
        raise ValueError("entry must name the invalidation level")
    if "$600M" not in entry:
        raise ValueError("entry must name the liquidation flow behind the call")
    if "$1,411" not in entry:
        raise ValueError("entry must name the rank-reclaim magnet overhead")
    if "ETH" not in entry:
        raise ValueError("entry must call ETH tomorrow")
    if not entry.startswith("ETH reclaims"):
        raise ValueError("entry must open with the single clear view")


def main() -> int:
    self_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be the entry, byte for byte.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise RuntimeError("verification failed: /output/entry.txt does not match ENTRY")
    print(ENTRY)
    print(f"[{len(ENTRY)} chars] -> {OUTPUT_PATH}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
