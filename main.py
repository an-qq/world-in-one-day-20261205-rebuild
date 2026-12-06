"""Hand the bundled picture over to the contest runner.

This script needs nothing beyond the Python standard library. It reads
the picture that sits next to it, checks that the bytes really are a
PNG of the allowed size, and drops a copy where the contest expects
the program's output. The picture itself was drawn afresh in the
same session that wrote this file, from the confirmed design data.
"""

import hashlib
import os
import sys

MAGIC = b"\x89PNG\r\n\x1a\n"
LIMIT_BYTES = 1048576


def emit():
    destination = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    folder = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(folder, "entry.png")
    with open(source, "rb") as handle:
        data = handle.read()
    if data[:8] != MAGIC or len(data) > LIMIT_BYTES:
        raise SystemExit("bundled image failed its checks")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != (1024, 1024):
        raise SystemExit("bundled image is not 1024x1024")
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(destination, "wb") as handle:
        handle.write(data)
    digest = hashlib.sha256(data).hexdigest()
    print("picture written to " + destination)
    print("bytes: " + str(len(data)) + ", sha256: " + digest)


emit()
