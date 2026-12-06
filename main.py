#!/usr/bin/env python3
"""Entry program: copy the front-page image to the output directory.

The image (entry.png) is drawn by make_image.py in this repository from
verified news of Sunday 6 December 2026. This program only copies it, so
both runs write identical bytes. Standard library only, no network.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst)


if __name__ == "__main__":
    sys.exit(main())
