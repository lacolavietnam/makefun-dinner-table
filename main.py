#!/usr/bin/env python3
"""Entry point for 'The Dinner Table Argument Line' (make.fun, program/v1).

Writes the entry line to /output/entry.txt.
"""

import os

ENTRY = (
    "Ordering your steak well-done isn't a preference \u2014 it's a confession "
    "that you don't actually like steak, you just like ketchup with "
    "something to chew on."
)


def validate(entry: str) -> None:
    """Fail loudly if the entry would miss the competition gate."""
    if not entry.strip():
        raise ValueError("entry is blank")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 180:
        raise ValueError(f"entry is {len(entry)} characters; gate is 1-180")


def main() -> None:
    validate(ENTRY)
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
