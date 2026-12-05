#!/usr/bin/env python3
"""make.fun entry: Sum up 4 December's world news in one image.

The image (poster.png) was rendered programmatically with PIL and is
bundled in this repository. This program simply copies it byte-for-byte
to /output/entry.png. No network access, no randomness, no time dependence:
two runs produce identical bytes.
"""
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "poster.png"
DST = Path("/output/entry.png")


def main() -> None:
    DST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST} ({DST.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
