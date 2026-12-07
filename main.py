#!/usr/bin/env python3
"""The Friday Ship Lie-Off \u2014 a one-line entry for make.fun.

Writes the entry's line to /output/entry.txt.
"""
import os

ENTRY = "It's a one-line change, the tests are green, and if it breaks, that's Monday-me's problem — he has a fresh on-call rotation."


assert 1 <= len(ENTRY) <= 140, "entry over the competition's 140-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
