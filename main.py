#!/usr/bin/env python3
"""Copy the finished news image into the output folder after checking it.

This entry ships a single pre-drawn picture, ``entry.png``.  The script
does not draw anything and does not fetch anything: it looks the picture
over, tells the operator about anything odd it finds, and then copies
the bytes through unchanged, so the delivered file is identical to the
one in this folder.
"""

import hashlib
import os
import shutil
import struct
import sys
import zlib

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_EDGE = 1024
MAX_BYTES = 1_048_576
SOURCE_NAME = "entry.png"


def source_path():
    """Return the picture that lives next to this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, SOURCE_NAME)


def output_folder():
    """Return the folder the copy should land in, making it if needed."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(chosen, exist_ok=True)
    return chosen


def collect_problems(blob):
    """Walk a PNG byte string and note every gate failure found."""
    problems = []

    if len(blob) > MAX_BYTES:
        problems.append(
            "size %d bytes is over the %d byte ceiling" % (len(blob), MAX_BYTES)
        )

    if len(blob) < 8 or blob[:8] != PNG_MAGIC:
        problems.append("first 8 bytes are not the PNG signature")
        return problems

    if len(blob) < 33:
        problems.append("file is too short to hold an IHDR chunk")
        return problems

    width, height = struct.unpack(">II", blob[16:24])
    if width > MAX_EDGE or height > MAX_EDGE:
        problems.append(
            "dimensions %dx%d exceed the %d px limit" % (width, height, MAX_EDGE)
        )

    cursor = 8
    saw_end = False
    while cursor + 8 <= len(blob):
        chunk_len = struct.unpack(">I", blob[cursor : cursor + 4])[0]
        chunk_kind = blob[cursor + 4 : cursor + 8]
        body_start = cursor + 8
        body_end = body_start + chunk_len
        if body_end + 4 > len(blob):
            problems.append(
                "chunk %r at offset %d runs past the end of the file"
                % (chunk_kind.decode("latin-1"), cursor)
            )
            break
        stored_crc = struct.unpack(">I", blob[body_end : body_end + 4])[0]
        actual_crc = zlib.crc32(chunk_kind + blob[body_start:body_end]) & 0xFFFFFFFF
        if stored_crc != actual_crc:
            problems.append(
                "chunk %r at offset %d fails its CRC check"
                % (chunk_kind.decode("latin-1"), cursor)
            )
        if chunk_kind == b"IEND":
            saw_end = True
            break
        cursor = body_end + 4

    if not saw_end:
        problems.append("no IEND chunk was found")

    return problems


def main():
    src = source_path()
    try:
        with open(src, "rb") as handle:
            blob = handle.read()
    except OSError as exc:
        print("cannot read %s: %s" % (src, exc), file=sys.stderr)
        return 1

    for item in collect_problems(blob):
        print("gate warning: %s" % item, file=sys.stderr)

    target = os.path.join(output_folder(), SOURCE_NAME)
    try:
        shutil.copyfile(src, target)
    except OSError as exc:
        print("cannot write %s: %s" % (target, exc), file=sys.stderr)
        return 1

    digest = hashlib.sha256(blob).hexdigest()
    print("sha256(entry.png) = %s" % digest, file=sys.stderr)
    print("copied %s -> %s" % (src, target), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
