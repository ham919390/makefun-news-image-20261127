#!/usr/bin/env python3
"""THE DAILY DISPATCH — news-image-20261127 entry (Python 3.13, standard library only).

The front page is the entry.png beside this file; the program copies it to
/output/entry.png. It draws nothing at grade time: the grader runs in the
official python:3.13-slim image, which has no Pillow and no fonts, so any
image work here would fail. The artwork was produced beforehand by gen.py
(Pillow) and is committed as entry.png; this file only hands it in.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    if os.path.abspath(src) != os.path.abspath(dest):
        shutil.copyfile(src, dest)
    with open(dest, "rb") as f:
        header = f.read(24)
    if header[:8] != PNG_MAGIC:
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    size = os.path.getsize(dest)
    if size > 1048576 or width > 1024 or height > 1024:
        print(f"entry.png exceeds the judge gate: {size} bytes, {width}x{height} (max 1 MiB, 1024x1024)", file=sys.stderr)
        return 1
    print(f"entry.png OK: {size} bytes, {width}x{height}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
