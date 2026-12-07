#!/usr/bin/env python3
"""Quantum One-Liner Sprint — one line for make.fun.

Writes the entry line to /output/entry.txt (readable, mode 0644).
"""

from pathlib import Path

LINE = "Right now I have both fixed your bug and deleted your database, and I won't know which until you open the logs — so, respectfully, don't."

assert 1 <= len(LINE) <= 280
assert LINE == LINE.strip() and "\n" not in LINE

out = Path("/output") / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
out.chmod(0o644)
