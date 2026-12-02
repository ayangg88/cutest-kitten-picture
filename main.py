#!/usr/bin/env python3
"""Entry program for the Cutest Kitten Picture Showdown.

The grader runs this in a sandbox with no network. Its only job is to
place one finished picture at /output/entry.png, inside the gate the
bounty sets: a whole PNG or JPEG, no more than 1 MiB, no side longer
than 1024 pixels.

The picture itself ships in the repo at assets/kitten.jpg. This script
checks the bytes before it copies them — JPEG signature, width and
height from the frame header, total size — and refuses to write
anything that would fail the gate. Only the standard library is used,
and nothing is read from outside the repository.
"""

import os
import struct
from pathlib import Path

BYTE_LIMIT = 1_048_576
SIDE_LIMIT = 1024
SOURCE_NAME = "kitten.jpg"


def frame_size(blob: bytes) -> tuple[int, int]:
    """Pull (width, height) out of a JPEG's first frame header."""
    if blob[:3] != b"\xff\xd8\xff":
        raise ValueError("kitten.jpg does not start with a JPEG marker")
    cursor = 2
    while cursor + 4 <= len(blob):
        if blob[cursor] != 0xFF:
            cursor += 1
            continue
        kind = blob[cursor + 1]
        if kind in (0xD8, 0xD9) or 0xD0 <= kind <= 0xD7:
            cursor += 2
            continue
        size = struct.unpack(">H", blob[cursor + 2:cursor + 4])[0]
        if kind in (0xC0, 0xC1, 0xC2):
            tall, wide = struct.unpack(">HH", blob[cursor + 5:cursor + 9])
            return wide, tall
        cursor += 2 + size
    raise ValueError("no frame header found in kitten.jpg")


def read_and_check(path: Path) -> bytes:
    blob = path.read_bytes()
    if len(blob) > BYTE_LIMIT:
        raise SystemExit(f"picture is {len(blob)} bytes, above the 1 MiB gate")
    wide, tall = frame_size(blob)
    if wide > SIDE_LIMIT or tall > SIDE_LIMIT:
        raise SystemExit(f"picture is {wide}x{tall}, above the 1024x1024 gate")
    print(f"picture ok: {wide}x{tall}, {len(blob)} bytes")
    return blob


def main() -> None:
    here = Path(__file__).resolve().parent
    blob = read_and_check(here / "assets" / SOURCE_NAME)
    destination = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.png"
    target.write_bytes(blob)
    back = target.read_bytes()
    if back != blob or len(back) != len(blob):
        raise SystemExit("written entry does not match the checked picture")
    print(f"entry written: {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
