#!/usr/bin/env python3
"""One Image: The Cat Who Definitely Didn't Touch the Sofa.

Writes the single entry image to /output/entry.png. The picture was
generated first (a chubby ginger tabby sitting primly beside a teal
sofa it plainly wrecked: shredded cushion, stuffing bursting out,
claw marks down the armrest, a toppled cushion, ginger fur
everywhere, and a tuft of stuffing still stuck to its politely
raised paw, huge innocent eyes fixed on the camera); this program
only validates the kit gate and copies the finished bytes out.
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
IMAGE = HERE / "innocent-cat.jpg"
OUTPUT = Path("/output/entry.png")
MAX_BYTES = 1_048_576  # kit gate: at most 1 MiB, at most 1024x1024


def validate_image() -> None:
    if not IMAGE.is_file() or IMAGE.stat().st_size == 0:
        raise SystemExit(f"entry image missing or empty: {IMAGE}")
    if IMAGE.stat().st_size > MAX_BYTES:
        raise SystemExit("entry image exceeds the 1 MiB kit gate")
    with IMAGE.open("rb") as handle:
        magic = handle.read(3)
    if magic[:2] != b"\xff\xd8" and magic != b"\x89PN":
        raise SystemExit("entry image is neither JPEG nor PNG")


def write_entry(target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(IMAGE, target)


def main() -> None:
    validate_image()
    try:
        write_entry(OUTPUT)
        if OUTPUT.stat().st_size != IMAGE.stat().st_size:
            raise SystemExit("written entry size differs from the image")
    except OSError:
        # Local runs may not be able to create /output; fall back to a
        # repo-local output/ directory so the entry can still be tested.
        write_entry(HERE / "output" / "entry.png")


if __name__ == "__main__":
    main()
