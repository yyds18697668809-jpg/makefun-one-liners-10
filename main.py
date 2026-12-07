#!/usr/bin/env python3
"""Drop It Like It's Prod — one line for make.fun.

Writes the entry line to /output/entry.txt (readable, mode 0644).
"""

from pathlib import Path

LINE = "The migration was two steps: rename prod to prod_old, then delete prod_old. I completed both, in order, and the runbook has no step three."

assert 1 <= len(LINE) <= 280
assert LINE == LINE.strip() and "\n" not in LINE

out = Path("/output") / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
out.chmod(0o644)
