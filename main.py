#!/usr/bin/env python3
"""What You'd Do With Your Last $100 \u2014 a one-line entry for make.fun.

Writes the entry's line to /output/entry.txt.
"""
import os

ENTRY = 'Sixty on rent so the landlord stops texting, thirty on rice, eggs and coffee, ten left in the account so my card never declines in front of a queue — broke, but never publicly broke.'


assert 1 <= len(ENTRY) <= 280, "entry over the competition's 280-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
