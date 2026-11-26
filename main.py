#!/usr/bin/env python3
"""Copy the pre-rendered front page to the grader output directory.

Stdlib only: os, shutil, struct, sys. No third-party imports, no network.
The image is rendered at build time by gen.py (Pillow) and committed as
entry.png next to this file; this script only validates it and copies it
to MAKEFUN_OUTPUT_DIR/entry.png so the grader can read it.

Validation performed before the copy:
  - entry.png exists next to this file
  - file size is at most 1 MiB (RULES.txt limit)
  - PNG magic bytes are present
  - IHDR width/height are exactly 1024x640 (numbers variant)
"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1024 * 1024
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 640
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    """Print an error to stderr and exit non-zero."""
    print("main.py: error: %s" % message, file=sys.stderr)
    sys.exit(1)


def source_path():
    """Return the absolute path of entry.png next to this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def read_png_dimensions(path):
    """Read width/height from a PNG IHDR chunk using only struct.

    Returns a (width, height) tuple. Raises ValueError on bad data.
    """
    with open(path, "rb") as handle:
        magic = handle.read(8)
        if magic != PNG_MAGIC:
            raise ValueError("not a PNG file (bad magic bytes)")
        # First chunk: 4-byte length, 4-byte type, then data.
        raw_length = handle.read(4)
        if len(raw_length) != 4:
            raise ValueError("truncated PNG (missing chunk length)")
        (length,) = struct.unpack(">I", raw_length)
        chunk_type = handle.read(4)
        if chunk_type != b"IHDR":
            raise ValueError("first PNG chunk is not IHDR")
        if length < 13:
            raise ValueError("IHDR chunk too short")
        ihdr = handle.read(13)
        if len(ihdr) != 13:
            raise ValueError("truncated PNG (short IHDR)")
        width, height = struct.unpack(">II", ihdr[:8])
        return width, height


def validate(path):
    """Check size, format and dimensions. Returns (width, height)."""
    if not os.path.isfile(path):
        fail("entry.png not found next to main.py: %s" % path)
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        fail("entry.png is %d bytes, over the 1 MiB limit" % size)
    if size == 0:
        fail("entry.png is empty")
    try:
        width, height = read_png_dimensions(path)
    except ValueError as exc:
        fail("entry.png failed PNG validation: %s" % exc)
    except OSError as exc:
        fail("could not read entry.png: %s" % exc)
    if width != EXPECTED_WIDTH or height != EXPECTED_HEIGHT:
        fail("entry.png is %dx%d, expected %dx%d"
             % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT))
    return width, height


def output_path():
    """Return MAKEFUN_OUTPUT_DIR/entry.png, creating the dir if needed."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    if not out_dir:
        out_dir = "out"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.png")


def main():
    """Validate entry.png, then copy it to the output directory."""
    src = source_path()
    width, height = validate(src)
    dst = output_path()
    # Copy bytes exactly; copyfile preserves content byte-for-byte.
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != os.path.getsize(src):
        fail("copied file size mismatch: %s" % dst)
    print("main.py: copied %s (%dx%d, %d bytes) -> %s"
          % (src, width, height, os.path.getsize(src), dst))
    return 0


if __name__ == "__main__":
    sys.exit(main())
