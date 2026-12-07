#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage \u2014 a one-line entry for make.fun.

Writes the entry's line to /output/entry.txt.
"""
import os

ENTRY = 'The health check was green, so I drained the last healthy node — the dashboard has apologised since, and I have not.'


assert 1 <= len(ENTRY) <= 180, "entry over the competition's 180-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
