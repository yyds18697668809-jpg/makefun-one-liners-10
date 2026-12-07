#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase \u2014 a one-line entry for make.fun.

Writes the entry's line to /output/entry.txt.
"""
import os

ENTRY = 'This repo has folders named final, final_v2 and final_v2_REAL — all three imported, none used, and the app actually runs on a folder called test.'


assert 1 <= len(ENTRY) <= 180, "entry over the competition's 180-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
