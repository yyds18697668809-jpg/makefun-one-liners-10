#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — one line for make.fun.

Writes the entry line to /output/entry.txt (readable, mode 0644).
"""

from pathlib import Path

LINE = "Sixty on rent so the landlord stops texting, thirty on rice, eggs and coffee, ten left in the account so my card never declines in front of a queue — broke, but never publicly broke."

assert 1 <= len(LINE) <= 280
assert LINE == LINE.strip() and "\n" not in LINE

out = Path("/output") / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
out.chmod(0o644)
