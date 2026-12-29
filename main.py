#!/usr/bin/env python3
"""Copy the pre-drawn entry image to /output/entry.png."""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as handle:
        header = handle.read(8)
    if header != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    if os.path.getsize(source) > 1024 * 1024:
        raise ValueError("entry.png exceeds the 1 MiB gate")
    os.makedirs("/output", exist_ok=True)
    # Copy to a temporary name first, then rename, so /output/entry.png
    # is never left half-written if the run is interrupted.
    temporary = "/output/.entry.png.tmp"
    shutil.copyfile(source, temporary)
    if os.path.getsize(temporary) != os.path.getsize(source):
        raise OSError("copied image size does not match the source")
    os.replace(temporary, "/output/entry.png")


if __name__ == "__main__":
    main()
