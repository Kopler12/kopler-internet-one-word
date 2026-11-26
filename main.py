#!/usr/bin/env python3
"""The Internet in One Word — entry program.

Writes the single word that best describes the whole internet
to /output/entry.txt.

The competition gate requires /output/entry.txt to be UTF-8 text of
1 to 30 characters, not whitespace-only. This program enforces that
range before writing anything.
"""

import os

WORD = "Procrastination"
MIN_LENGTH = 1
MAX_LENGTH = 30


def main():
    word = WORD.strip()
    if not word:
        raise ValueError("entry word must not be empty or whitespace-only")
    if not MIN_LENGTH <= len(word) <= MAX_LENGTH:
        raise ValueError(
            f"entry word must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(word)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(word)
    print(f"Wrote {word!r} ({len(word)} characters) to /output/entry.txt")


if __name__ == "__main__":
    main()
