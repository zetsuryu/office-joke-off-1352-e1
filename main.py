#!/usr/bin/env python3
"""One-sentence office joke entry for the make.fun bounty
"The One-Sentence Office Joke-Off".

Writes the entry line to /output/entry.txt (UTF-8, one line plus a
trailing newline) and prints its character count and text.
"""

import os

ENTRY = "My badge photo is so old that security once escorted me to my own desk as a visitor."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    entry = ENTRY.strip()
    if not entry or "\n" in entry:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(entry) <= 199:
        raise ValueError("entry must be 1-199 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(f"{len(entry)} characters")
    print(entry)


if __name__ == "__main__":
    main()
