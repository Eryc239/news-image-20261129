#!/usr/bin/env python3
"""Write the 29 Nov 2026 world-news summary image to /output/entry.png.

The image is bundled in this repository as base64 text (entry.png.b64);
this program decodes it, so both runs write identical bytes and no
network is used.
"""
import base64
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png.b64"
DST = Path("/output/entry.png")


def main():
    DST.parent.mkdir(parents=True, exist_ok=True)
    DST.write_bytes(base64.b64decode(SRC.read_text().strip()))


if __name__ == "__main__":
    main()
