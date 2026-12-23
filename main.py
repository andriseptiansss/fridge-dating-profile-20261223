#!/usr/bin/env python3
"""Your Fridge Writes Your Dating Profile.

Writes one line (1-200 characters) to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).
"""
import os
from pathlib import Path

LINE = (
    "He keeps four open hot sauces and basically no food, but he'll "
    "answer your texts fast, he's in here every 20 minutes checking "
    "if anything new showed up."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit(f"line is {len(LINE)} chars, gate is 1-200")
    if "\n" in LINE:
        raise SystemExit("entry has to stay one line")
    if "http" in LINE or "@" in LINE:
        raise SystemExit("no links or handles allowed")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
