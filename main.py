#!/usr/bin/env python3
"""The Houseplant's Long Memory.

A program/v1 entry (Python 3.13, standard library only) that writes one
original line, the note a neglected houseplant leaves for the person who
forgot to water it, to /output/entry.txt.

The note is fixed text, written by the author for this competition: no
randomness, no network, no input files. Every run writes the same bytes.
"""

import os

ENTRY = (
    "No rush, I have only been holding this same droop since Tuesday, and "
    "the soil has quite given up pretending to be damp."
)

MAX_CHARS = 200  # Gate in RULES.txt: /output/entry.txt, 1 to 200 characters.


def main() -> None:
    text = ENTRY.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, outside the 1..{MAX_CHARS} gate"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(f"Wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
