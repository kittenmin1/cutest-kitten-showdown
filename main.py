#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown - make.fun entry.

The picture was generated for this competition and ships in the
repository as ``entry.png`` (a JPEG-encoded image, 1024x1024,
231,794 bytes - the gate accepts a whole PNG or JPEG at most
1 MiB and 1024x1024 pixels).

This program's whole job is to deliver that picture to the
harness: it copies the image that sits beside it to
``/output/entry.png``. It is deterministic, offline and uses
only the Python standard library.
"""

import os
import shutil
import sys

IMAGE_NAME = "entry.png"


def find_source() -> str:
    """Locate the shipped picture, preferring this file's folder."""
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(here, IMAGE_NAME),
        os.path.join(os.getcwd(), IMAGE_NAME),
        IMAGE_NAME,
    ]
    for path in candidates:
        if os.path.isfile(path):
            return path
    raise FileNotFoundError(f"{IMAGE_NAME} not found beside main.py")


def output_path() -> str:
    """Return the harness output path, with a local fallback."""
    preferred = os.path.join("/output", IMAGE_NAME)
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return preferred
    except OSError:
        pass
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, IMAGE_NAME)


def main() -> int:
    source = find_source()
    target = output_path()
    shutil.copyfile(source, target)
    size = os.path.getsize(target)
    print(f"wrote {target} ({size} bytes) from {source}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
