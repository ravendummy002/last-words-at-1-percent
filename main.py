#!/usr/bin/env python3
"""Last Words at 1 Percent.

Writes one line: the last words of a phone at 1% battery, in the
phone's own voice as the power runs out. Stdlib only, no input.
"""

import os

ENTRY = (
    "Final confession: that 1% could've lasted hours, but you opened "
    "TikTok 'for five minutes' at 2 a.m. This one's on you."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
