#!/usr/bin/env python3
"""Write one resigned line from a houseplant to entry.txt.

The joke is in the specific domestic detail: somebody turned the pot
around once, months ago, and never turned it back. The plant has not
complained. It has simply settled into its new life facing the wall.
"""

import os
from pathlib import Path

LINE = (
    "I've been facing the wall since March. "
    "The wallpaper and I have stopped pretending this is temporary."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(LINE)}")
    if "\n" in LINE:
        raise ValueError("line must be a single line")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
