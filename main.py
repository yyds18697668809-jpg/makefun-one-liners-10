#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That — one line for make.fun.

Writes the entry line to /output/entry.txt (readable, mode 0644).
"""

from pathlib import Path

LINE = "Miso — she climbed into the empty ramen bowl on night one, and we have not argued with her since."

assert 1 <= len(LINE) <= 200
assert LINE == LINE.strip() and "\n" not in LINE

out = Path("/output") / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
out.chmod(0o644)
