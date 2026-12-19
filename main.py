#!/usr/bin/env python3
"""Write one funny line: the umbrella's excuse for vanishing in the rain."""
import os
from pathlib import Path

LINE = "I didn't vanish, I took a promotion: the hallway coat stand offered dry work, no wind, and no more being shoved headfirst into a dripping tote bag."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
