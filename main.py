"""Cutest Kitten Picture Showdown — entry program.

The bounty is a program/v1 competition: the entry program runs in a
sandbox with no network and must write one image to /output/entry.png.
The gate accepts a whole PNG or JPEG of at most 1 MiB and at most
1024 by 1024 pixels.

This program ships the finished picture with the repository
(assets/kitten.jpg, an AI-generated image made for this entry) and
writes it out unchanged. It uses only the standard library, reads
nothing outside the repository, and touches no network.

The picture: a tiny cream kitten with huge blue eyes peeking over the
rim of a chunky-knit cream blanket, one small paw draped over the
edge, in warm golden morning light. One kitten, face large and
centred, no text, no watermark — the cuteness lands in the first
second, which is exactly what the judge brief rewards: warmth of the
kitten first, then craft, then a fresh small moment.
"""

import os
import shutil
import struct
from pathlib import Path

MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024


def jpeg_dimensions(data: bytes) -> tuple[int, int]:
    """Return (width, height) from a JPEG byte string (SOF0/SOF1/SOF2)."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG: missing SOI marker")
    pos = 2
    while pos < len(data) - 1:
        if data[pos] != 0xFF:
            pos += 1
            continue
        marker = data[pos + 1]
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        if pos + 4 > len(data):
            break
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0, SOF1, SOF2
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        pos += 2 + length
    raise ValueError("no JPEG SOF marker found")


def main() -> None:
    repo_root = Path(__file__).resolve().parent
    source = repo_root / "assets" / "kitten.jpg"
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    target = out_dir / "entry.png"

    data = source.read_bytes()
    if len(data) > MAX_BYTES:
        raise SystemExit(f"kitten.jpg is {len(data)} bytes, over the 1 MiB gate")
    width, height = jpeg_dimensions(data)
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise SystemExit(f"image is {width}x{height}, over the 1024x1024 gate")

    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    written = target.stat().st_size
    print(f"wrote {target} ({width}x{height}, {written} bytes)")


if __name__ == "__main__":
    main()
