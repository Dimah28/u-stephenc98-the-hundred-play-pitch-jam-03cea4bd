#!/usr/bin/env python3
"""Dead Letter Office — entry for The Hundred-Play Pitch Jam.

Writes the four-line game pitch to /output/entry.txt and prints it.
The pitch is exactly four lines: name, one-sentence hook, the first
30 seconds, and why you come back — 450 characters, 79 words.
"""

import os

ENTRY_LINES = [
    "Name: Dead Letter Office",
    "Hook: You sort undeliverable mail for the dead, and every letter you misdeliver rewrites someone's afterlife.",
    "Core loop: In your first 30 seconds you slit one envelope, read its three clues, and stamp it to one of six afterlives before your candle burns down.",
    "Why replay: Each run deals a new stack of 40 letters from 200 handwritten ones, and every letter you misdeliver sends its ghost to haunt your office on the next run.",
]

ENTRY_TEXT = "\n".join(ENTRY_LINES) + "\n"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(ENTRY_TEXT, end="")


if __name__ == "__main__":
    main()
