#!/usr/bin/env python3
"""Write the stored one-line excuse to the grader output directory."""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "line.txt"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    text = source.read_text(encoding="utf-8").strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry line must be 1-200 characters")
    shutil.copyfile(source, out_dir / "entry.txt")


if __name__ == "__main__":
    main()
