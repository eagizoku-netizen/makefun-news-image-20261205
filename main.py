#!/usr/bin/env python3
"""Copy news.png to the output path after validating it.

Standard library only. Reads news.png next to this file (absolute path
derived from __file__), verifies the PNG signature, every chunk's CRC,
1024x1024 dimensions and the 1 MiB size limit, then copies the bytes to
$MAKEFUN_OUTPUT_DIR/entry.png (default ./out/entry.png).
"""
import os
import struct
import sys
import zlib

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def fail(message):
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def validate(data):
    if len(data) > MAX_BYTES:
        fail("image is %d bytes, over the 1 MiB limit" % len(data))
    if len(data) < 8 or data[:8] != PNG_SIGNATURE:
        fail("not a PNG file")
    pos = 8
    width = height = None
    seen_iend = False
    while pos < len(data):
        if pos + 8 > len(data):
            fail("truncated chunk header")
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        end = pos + 12 + length
        if end > len(data):
            fail("truncated chunk %r" % ctype)
        chunk = data[pos + 4:pos + 8 + length]
        stored_crc = struct.unpack(">I", data[pos + 8 + length:pos + 12 + length])[0]
        if zlib.crc32(chunk) & 0xFFFFFFFF != stored_crc:
            fail("bad CRC in chunk %r" % ctype)
        if ctype == b"IHDR":
            if length != 13:
                fail("bad IHDR length")
            width, height = struct.unpack(">II", data[pos + 8:pos + 16])
        elif ctype == b"IEND":
            seen_iend = True
            if end != len(data):
                fail("trailing data after IEND")
        pos = end
    if width is None:
        fail("missing IHDR chunk")
    if not seen_iend:
        fail("missing IEND chunk")
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        fail("image is %dx%d, expected 1024x1024" % (width, height))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "news.png")
    try:
        with open(src, "rb") as fh:
            data = fh.read()
    except OSError as exc:
        fail("cannot read news.png: %s" % exc)
    validate(data)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    out_path = os.path.join(out_dir, "entry.png")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(out_path, "wb") as fh:
            fh.write(data)
    except OSError as exc:
        fail("cannot write %s: %s" % (out_path, exc))
    print("wrote %s (%d bytes)" % (out_path, len(data)))


if __name__ == "__main__":
    main()
