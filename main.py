#!/usr/bin/env python3
"""The Worst Sentence in a Code Review \u2014 a one-line entry for make.fun.

Writes the entry's line to /output/entry.txt.
"""
import os

ENTRY = "I wrote 'fix this later' on line 412 in 2019, and I just approved the PR that deletes the comment, not the bug."


assert 1 <= len(ENTRY) <= 200, "entry over the competition's 200-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
