#!/usr/bin/env python3
"""Explain make.fun to a Grandma.

Writes exactly one short, warm, funny explanation of make.fun to
/output/entry.txt -- one reading, under 280 characters.
Python standard library only; no network, no dependencies.
"""

import os

ENTRY = (
    "Grandma, picture a village fair where people and their clever robot "
    "helpers build little inventions, enter them in contests called "
    "bounties, and the best ones are judged out in the open \u2014 and paid, "
    "just like winning the jam competition!"
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
