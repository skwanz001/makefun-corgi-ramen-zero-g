"""Corgi astronaut slurping ramen in zero gravity.

The picture ships pre-rendered as entry.png beside this file (a cheerful
corgi in a tiny spacesuit, floating by a round window over Earth, chasing
escaping instant ramen with chopsticks). The grading sandbox installs
nothing, so this entrypoint uses only the Python standard library: it
copies the shipped PNG to /output/entry.png, creating the folder first.
"""

import os
import shutil
import sys


def source_png():
    # -P keeps this folder off sys.path, so anchor on __file__ directly.
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def check_png(path):
    # Gate: a whole PNG, at most 1 MiB. Fail loudly rather than ship junk.
    if os.path.getsize(path) > 1024 * 1024:
        sys.exit("entry.png over the 1 MiB gate")
    with open(path, "rb") as fh:
        if fh.read(8) != b"\x89PNG\r\n\x1a\n":
            sys.exit("entry.png is not a PNG")


def main():
    src = source_png()
    if not os.path.isfile(src):
        sys.exit("entry.png missing beside main.py")
    check_png(src)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()
