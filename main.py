#!/usr/bin/env python3
"""Entry program for news-image-20261127: copy entry.png to the output dir.

The image is drawn by draw_image.py (run at build time); this program
only copies the shipped bytes, then verifies the copy's sha256 against
the source so both graded runs write identical bytes.
"""
import hashlib
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        sys.stderr.write("MAKEFUN_OUTPUT_DIR is not set\n")
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    src_hash = hashlib.sha256(data).hexdigest()
    with open(dst, "wb") as f:
        f.write(data)
    with open(dst, "rb") as f:
        dst_hash = hashlib.sha256(f.read()).hexdigest()
    if src_hash != dst_hash:
        sys.stderr.write("sha256 mismatch after copy\n")
        return 1
    print("entry.png copied, sha256 " + src_hash)
    return 0


if __name__ == "__main__":
    sys.exit(main())
