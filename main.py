#!/usr/bin/env python3
"""Copy the pre-drawn front page to the output directory.

The entry image is drawn at build time by draw.py (Pillow) and shipped in
this repository as entry.png. This program is standard-library only: it
copies those exact bytes to $MAKEFUN_OUTPUT_DIR/entry.png (or ./output),
so two runs write identical bytes and no network is needed.
"""
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    src = HERE / "entry.png"
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({dst.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
