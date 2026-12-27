#!/usr/bin/env python3
"""The Cat Who Definitely Didn't Touch the Sofa.

Copies the finished entry image (entry.png, shipped in this repo)
to /output/entry.png for the judge.
"""

import os
import shutil
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # gate limit: at most 1 MiB


def check_image(path: str) -> None:
    """Fail loudly rather than ship an image the gate would refuse."""
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, gate allows 1..{MAX_BYTES}")
    with open(path, "rb") as handle:
        if handle.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            raise SystemExit("entry.png is not a PNG")


def copy_to(source: str, destination: str) -> None:
    directory = os.path.dirname(destination)
    if directory:
        os.makedirs(directory, exist_ok=True)
    if os.path.abspath(source) == os.path.abspath(destination):
        return  # fallback landed on the source itself; nothing to do
    tmp = destination + ".tmp"
    shutil.copyfile(source, tmp)
    os.replace(tmp, destination)


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        raise SystemExit(f"missing shipped image: {source}")
    check_image(source)
    try:
        copy_to(source, "/output/entry.png")
    except OSError as error:  # /output unavailable (local run): fall back
        print(f"/output not writable ({error}); using ./entry.png", file=sys.stderr)
        copy_to(source, os.path.join(os.getcwd(), "entry.png"))


if __name__ == "__main__":
    main()
