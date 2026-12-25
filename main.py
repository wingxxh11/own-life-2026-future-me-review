#!/usr/bin/env python3
"""Write the own-life-2026 future-me review sentence to /output/entry.txt."""

import os

SENTENCE = (
    "Two stars for my 2026: I left future me 118 sticky-note problems, "
    "and in December future me finally showed up, read the fridge, "
    "and resigned on day one."
)

OUTPUT_DIR = "/output"
ENTRY_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

MIN_LENGTH = 1
MAX_LENGTH = 200


def validate(text):
    """Reject text containing newlines or length outside 1-200 chars."""
    if "\n" in text or "\r" in text:
        return False
    if len(text) < MIN_LENGTH or len(text) > MAX_LENGTH:
        return False
    return True


def main():
    if not validate(SENTENCE):
        raise ValueError("sentence failed validation")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
