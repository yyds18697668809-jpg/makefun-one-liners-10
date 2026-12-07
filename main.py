#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — one line for make.fun.

Writes the entry line to /output/entry.txt (readable, mode 0644).
"""

from pathlib import Path

LINE = "Your agent calls itself autonomous, but it has never finished a task without texting you 'quick question' first."

assert 1 <= len(LINE) <= 160
assert LINE == LINE.strip() and "\n" not in LINE

out = Path("/output") / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
out.chmod(0o644)
