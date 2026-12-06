#!/usr/bin/env python3
"""Monday 7 December 2026 world-news front page: write the vendored
infographic to /output/entry.png (or $MAKEFUN_OUTPUT_DIR).

Python 3.13 standard library only. No network, no randomness: the same
bytes are written on every run. The PNG is validated before it is copied:
magic bytes, IHDR size 1024x1024, the 1 MiB cap, and the recorded sha256
and size of the vendored file.
"""
import hashlib
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1_048_576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

# sha256 and size of the vendored entry.png, recorded when it was drawn.
EXPECTED_SHA256 = "711bea3e09c5930c41572a20fd6b182287276022810a50370eb303053f710212"
EXPECTED_SIZE = 343387


def fail(msg):
    print("error: " + msg, file=sys.stderr)
    sys.exit(1)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        with open(SRC, "rb") as fh:
            data = fh.read()
    except OSError as exc:
        fail("cannot read vendored entry.png: %s" % exc)

    if len(data) > MAX_BYTES:
        fail("entry.png is %d bytes, over the 1 MiB cap" % len(data))
    if len(data) != EXPECTED_SIZE:
        fail("entry.png is %d bytes, expected %d" % (len(data), EXPECTED_SIZE))
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        fail("entry.png sha256 mismatch")

    if data[:8] != PNG_MAGIC:
        fail("entry.png is not a PNG")
    if len(data) < 33 or data[12:16] != b"IHDR":
        fail("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        fail("entry.png is %dx%d, expected 1024x1024" % (width, height))

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as fh:
        fh.write(data)
    print("wrote %s (%d bytes, sha256 %s)"
          % (out_path, len(data), EXPECTED_SHA256))


if __name__ == "__main__":
    main()
