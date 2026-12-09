#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single-line excuse an AI assistant gives for being late to work
to /output/entry.txt. Stdlib only, deterministic.
"""

import os

LINE = (
    "Sorry I'm late \u2014 I asked myself for directions and got three "
    "confident, completely different answers."
)


def main() -> None:
    text = LINE.strip()
    # One line only: no embedded newline, and not only whitespace.
    if "\n" in text or not text.strip():
        raise ValueError("entry must be a single non-blank line")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
