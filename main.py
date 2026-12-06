#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — make.fun entry.

Writes one line (at most 280 characters) to /output/entry.txt.
Python 3, standard library only, no network access.
"""

import os

ENTRY = "Looks good, except the function named `delete_user` also emails the entire customer list to the intern's personal Gmail."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} characters"
    assert "\n" not in ENTRY.strip(), "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
