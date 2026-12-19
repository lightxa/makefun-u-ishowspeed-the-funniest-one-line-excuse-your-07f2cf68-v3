#!/usr/bin/env python3
"""Write one funny line: the umbrella's excuse for vanishing in the rain."""
import os
from pathlib import Path

LINE = "I didn't vanish, I got promoted to hallway coat stand: same hook, better hours, no wind up my skirt, and nobody stuffs me headfirst into a dripping tote."


def main() -> None:
    assert LINE.strip() and "\n" not in LINE, "entry must be exactly one non-empty line"
    assert len(LINE) <= 200, "one-liner must stay punchy"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
