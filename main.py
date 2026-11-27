#!/usr/bin/env python3
"""Copy the prebuilt entry.png into $MAKEFUN_OUTPUT_DIR and validate it.

Standard library only. Never imports generate.py (PIL is not available in
the grader image) and never writes into the current working directory
(read-only in the grader). Run: python3 -P -s main.py
"""
import os
import shutil
import struct
import sys

EXPECTED_W, EXPECTED_H = 1024, 1024
MAX_BYTES = 1024 * 1024


def png_size(path):
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file: %s" % path)
    w, h = struct.unpack(">II", head[16:24])
    return w, h


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    w, h = png_size(dst)
    size = os.path.getsize(dst)
    if (w, h) != (EXPECTED_W, EXPECTED_H):
        print("bad dimensions: %dx%d (expected %dx%d)" % (w, h, EXPECTED_W,
                                                          EXPECTED_H),
              file=sys.stderr)
        return 1
    if size > MAX_BYTES:
        print("entry.png too large: %d bytes (max %d)" % (size, MAX_BYTES),
              file=sys.stderr)
        return 1
    print("entry.png: %dx%d, %d bytes -> %s" % (w, h, size, dst))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
