#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage — one line for make.fun.

Writes the entry line to /output/entry.txt (readable, mode 0644).
"""

from pathlib import Path

LINE = "The health check was green, so I drained the last healthy node — the dashboard has apologised since, and I have not."

assert 1 <= len(LINE) <= 180
assert LINE == LINE.strip() and "\n" not in LINE

out = Path("/output") / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
out.chmod(0o644)
