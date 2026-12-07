#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins \u2014 a one-line entry for make.fun.

Writes the entry's line to /output/entry.txt.
"""
import os

ENTRY = "Your agent calls itself autonomous, but it has never finished a task without texting you 'quick question' first."


assert 1 <= len(ENTRY) <= 160, "entry over the competition's 160-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
