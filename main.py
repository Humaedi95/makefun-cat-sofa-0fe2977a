#!/usr/bin/env python3
"""Write the single entry image to /output/entry.png.

The image (an orange tabby sitting innocently beside the sofa it
definitely did not touch) lives beside this file as entry-image.png.
This program simply copies it to the output location the gate reads.
"""

import os
import shutil
import sys


MAX_BYTES = 1024 * 1024  # gate limit: at most 1 MiB
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def validate_source(source: str) -> bool:
    """Check the bundled image is a whole PNG within the gate size limit."""
    size = os.path.getsize(source)
    if size == 0 or size > MAX_BYTES:
        print(f"source image size {size} outside 1..{MAX_BYTES}", file=sys.stderr)
        return False
    with open(source, "rb") as fh:
        if fh.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            print("source image is not a PNG", file=sys.stderr)
            return False
    return True


def write_atomically(source: str, dest: str) -> None:
    """Copy via a temp file in the destination dir, then rename into place,
    so a reader never sees a half-written entry.png."""
    dest_dir = os.path.dirname(dest)
    os.makedirs(dest_dir, exist_ok=True)
    tmp = os.path.join(dest_dir, ".entry.png.tmp")
    shutil.copyfile(source, tmp)
    os.replace(tmp, dest)


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry-image.png")
    if not os.path.isfile(source):
        print(f"missing source image: {source}", file=sys.stderr)
        return 1
    if not validate_source(source):
        return 1

    destinations = ["/output/entry.png", os.path.join(os.getcwd(), "entry.png")]
    for dest in destinations:
        try:
            write_atomically(source, dest)
            print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
            return 0
        except OSError:
            continue

    print("could not write entry.png anywhere", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
