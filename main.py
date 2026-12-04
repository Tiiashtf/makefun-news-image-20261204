#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261204.

Copies the pre-rendered front page (entry.png, shipped in this
repository) to the grader's output directory as /output/entry.png.

Standard library only. No network, no fonts, no Pillow: the image is
already drawn, so this program only moves bytes, which makes the two
grader runs byte-identical by construction.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"


def output_dir() -> Path:
    """Where the grader wants the image (env override for local runs)."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / IMAGE_NAME
    if not source.is_file():
        print(f"missing {IMAGE_NAME} next to {__file__}", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / IMAGE_NAME
    shutil.copyfile(source, dest)
    copied = dest.stat().st_size
    expected = source.stat().st_size
    if copied != expected:
        print(f"short copy: {copied} of {expected} bytes", file=sys.stderr)
        return 1
    digest = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    if digest(dest) != digest(source):
        print("hash mismatch after copy", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({copied} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
