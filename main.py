#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line.

Writes one line, at most 200 characters, to /output/entry.txt:
the wallet itself, the morning after payday, naming exactly
what emptied it and what sad little assets remain.
"""

# Revised: pinned the heist to three minutes (9:04 rich, 9:07 robbed),
# dated the abandoned gym to February, and landed on the bus pass
# rebranded as a portfolio — the wallet's last shred of dignity.
LINE = (
    "At 9:04 I was rich; by 9:07 autopay had taken rent, phone, "
    "and the gym I haven't visited since February — now I hold "
    "$11.36, two coins, and a bus pass I call my portfolio."
)

import os


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars"
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
