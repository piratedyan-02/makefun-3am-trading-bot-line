#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "Funniest 3 AM Trading Bot Status Line"
($2, https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205), by @piratedyan-02.
The line is fixed and deterministic (123 characters, under 140).
"""
import os
from pathlib import Path

LINE = "3 AM update: I panic-sold, FOMO-bought it back higher, and renamed the loss 'tuition' so the spreadsheet looks educational."

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
