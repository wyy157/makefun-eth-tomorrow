#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes a short ETH forecast for the next day — price call, thesis,
invalidation level — to /output/entry.txt.
"""

import os

LINE = (
    "Call: ETH closes tomorrow near $1,285 (from $1,323 now). "
    "Thesis: BTC already slipped from ~$44,493 to $43,414 today, and ETH "
    "follows BTC-led risk-off with a lag \u2014 the higher-beta leg. Spot selling "
    "hits ETH/BTC as leveraged longs unwind, so each bounce meets fresh "
    "supply, not dip-buying, and with no ETH catalyst due tomorrow the path "
    "of least resistance is down through $1,300 to $1,285, the last "
    "consolidation shelf. Invalidation: a daily close above $1,350 \u2014 BTC "
    "stabilized, buyers absorbing supply, thesis wrong."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
