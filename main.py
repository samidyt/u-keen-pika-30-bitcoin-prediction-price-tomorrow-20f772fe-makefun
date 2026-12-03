#!/usr/bin/env python3
"""Bitcoin close forecast for Sunday 6 December 2026 — make.fun entry.

Text-only forecast. No funds, no trading, no wallet involved.
"""
import os

HIGH = 60177
LOW = 52058
FIB = 0.382


def retracement_target(high, low, ratio):
    """38.2% retracement of the high-to-low drop, rounded to $1,000."""
    level = low + ratio * (high - low)
    return int(round(level / 1000.0)) * 1000


def build_entry(target):
    price = "${:,}".format(target)
    return (
        "Bitcoin closes Sunday 6 December at " + price + ". "
        "Thursday's 11% flush to $52,000, the lowest since Aug 2024, "
        "cleared leverage as ETFs bought $190M on 2 Dec. "
        "The oversold bounce retraces 38% of the $60k-$52k drop "
        "to " + price + ". "
        "Wrong if a daily close breaks $52,000, opening $50,000."
    )


def main():
    target = retracement_target(HIGH, LOW, FIB)
    entry = build_entry(target)
    assert 1 <= len(entry) <= 280, "entry length outside 1-280"
    assert "$55,000" in entry
    assert "$52,000" in entry  # invalidation level named in the entry
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
