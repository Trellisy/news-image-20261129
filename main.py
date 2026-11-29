#!/usr/bin/env python3
"""news-image-20261129 entry: write the day's world overview to /output/entry.png.

The image (entry.png, 1024x1024 PNG) sums up the world news of Sunday
29 November 2026: Spain's snap election, Beijing's reaction to Taiwan's
local elections, the Houthi missile intercepted over Riyadh, the Swiss
arms-export referendum, eight nations urging Palestinian Authority
elections, the Falklands oil ruling, the Myanmar wedding airstrikes, the
East Darfur attacks, Labor's landslide loss in Victoria, Iran's use of
Starlink, the OPEC+ talks, Trump's SEC "super intelligence" plan and the
Jharkhand highway crash -- 37 stories across 12 regions, 13 drawn scene
cards, a world map with numbered pins, a UTC timeline, a numbers strip,
24 more one-line stories, a HOW SURE legend and a DATE CHECK bar naming
the 28 November stories left out.

The program uses only the standard library, touches no network, and
writes the same bytes on every run: it copies the image the repository
holds. The image itself was drawn in code (see work/gen.py in the build
notes) from the verified story list in research.md.

Local run: mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path: Path) -> tuple[int, int]:
    """Width and height from a PNG IHDR chunk."""
    with path.open("rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def check_limits(path: Path) -> list[str]:
    """Gate limits the picture must stay inside; warnings only, like the kit."""
    problems = []
    size = path.stat().st_size
    if size > MAX_BYTES:
        problems.append(f"picture cap: {size:,} bytes, over {MAX_BYTES:,}")
    width, height = png_size(path)
    if width > MAX_SIDE or height > MAX_SIDE:
        problems.append(f"picture size: {width}x{height}, over {MAX_SIDE}x{MAX_SIDE}")
    return problems


def main() -> int:
    for line in check_limits(SRC):
        print(line, file=sys.stderr)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    shutil.copyfile(SRC, dst)
    src_hash = hashlib.sha256(SRC.read_bytes()).hexdigest()
    dst_hash = hashlib.sha256(dst.read_bytes()).hexdigest()
    if src_hash != dst_hash:
        print("copy mismatch: source and output differ", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({dst.stat().st_size} bytes, sha256 {dst_hash[:16]}...)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
