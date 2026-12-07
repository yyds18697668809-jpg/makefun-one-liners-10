#!/usr/bin/env python3
"""Drop It Like It's Prod \u2014 a one-line entry for make.fun.

Writes the entry's line to /output/entry.txt.
"""
import os

ENTRY = 'The migration was two steps: rename prod to prod_old, then delete prod_old. I completed both, in order, and the runbook has no step three.'


assert 1 <= len(ENTRY) <= 280, "entry over the competition's 280-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
