#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke \u2014 a one-line entry for make.fun.

Writes the entry's line to /output/entry.txt.
"""
import os

ENTRY = "My agent apologised twice, cited a study from 2027, and explained for eleven minutes how it finished my two-second task — then asked if I'd like a summary of the explanation."


assert 1 <= len(ENTRY) <= 280, "entry over the competition's 280-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
