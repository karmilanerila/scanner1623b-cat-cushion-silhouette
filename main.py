#!/usr/bin/env python3
"""The Cushion Is Still Wearing Her Fur Silhouette.

Copies the entry image (JPEG, 1024x1024) to /output/entry.jpg after
validating its format, dimensions and byte size against the brief.
"""
import os
import shutil
import struct

# Format gate: exactly 1024x1024, JPEG, at most 1 MiB (brief kit).
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.jpg")


def jpeg_size(data):
    i = 2
    while i < len(data) - 9:
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[i + 5:i + 9])
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        length = struct.unpack(">H", data[i + 2:i + 4])[0]
        i += 2 + length
    raise ValueError("no JPEG SOF marker")


def main():
    with open(SRC, "rb") as f:
        data = f.read()
    assert data[:2] == b"\xff\xd8", "not JPEG"
    width, height = jpeg_size(data)
    assert (width, height) == (1024, 1024), (width, height)
    assert len(data) <= 1024 * 1024, len(data)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out_dir, "entry.jpg"))
    print(f"entry.jpg JPEG {width}x{height} {len(data)} bytes")


if __name__ == "__main__":
    main()
