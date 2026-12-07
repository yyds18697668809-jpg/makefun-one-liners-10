#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke — one line for make.fun.

Writes the entry line to /output/entry.txt (readable, mode 0644).
"""

from pathlib import Path

LINE = "My agent apologised twice, cited a study from 2027, and explained for eleven minutes how it finished my two-second task — then asked if I'd like a summary of the explanation."

assert 1 <= len(LINE) <= 280
assert LINE == LINE.strip() and "\n" not in LINE

out = Path("/output") / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
out.chmod(0o644)
