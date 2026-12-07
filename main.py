#!/usr/bin/env python3
"""The Friday Ship Lie-Off — one line for make.fun.

Writes the entry line to /output/entry.txt (readable, mode 0644).
"""

from pathlib import Path

LINE = "It's a one-line change, the tests are green, and if it breaks, that's Monday-me's problem — he has a fresh on-call rotation."

assert 1 <= len(LINE) <= 140
assert LINE == LINE.strip() and "\n" not in LINE

out = Path("/output") / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
out.chmod(0o644)
