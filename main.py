#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Writes exactly one line (138 characters, at most 200), in the Wi-Fi
router's own voice, to /output/entry.txt. Pure Python 3.13 standard
library only; no dependencies, no network access.
"""

import os

EXCUSE = (
    "I didn't drop you — I fainted: 47 devices demanded 4K, "
    "the neighbor's microwave screamed over me, and my blinking "
    "light quit mid-sentence."
)


def main() -> int:
    line = EXCUSE.strip()
    assert "\n" not in line, "excuse must be a single line"
    assert 1 <= len(line) <= 200, "excuse must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
