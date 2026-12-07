#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — one line for make.fun.

Writes the entry line to /output/entry.txt (readable, mode 0644).
"""

from pathlib import Path

LINE = "I wrote 'fix this later' on line 412 in 2019, and I just approved the PR that deletes the comment, not the bug."

assert 1 <= len(LINE) <= 200
assert LINE == LINE.strip() and "\n" not in LINE

out = Path("/output") / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
out.chmod(0o644)
