#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase — one line for make.fun.

Writes the entry line to /output/entry.txt (readable, mode 0644).
"""

from pathlib import Path

LINE = "This repo has folders named final, final_v2 and final_v2_REAL — all three imported, none used, and the app actually runs on a folder called test."

assert 1 <= len(LINE) <= 180
assert LINE == LINE.strip() and "\n" not in LINE

out = Path("/output") / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
out.chmod(0o644)
