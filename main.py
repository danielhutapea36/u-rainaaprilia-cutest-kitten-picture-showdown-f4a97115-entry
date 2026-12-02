#!/usr/bin/env python3
"""First Rain — a kitten's first rainy day, as one picture.

The entry is ``entry.png``: a 1024 by 1024 picture of a tiny grey
kitten in a bright yellow raincoat, sitting in a shallow puddle and
reaching up with one paw towards a falling raindrop, huge round eyes
looking up. This script is the whole program: it checks that the
picture is a whole, well-formed PNG of the right size and copies it
to the output folder.

Only the standard library is used (``hashlib``, ``os``, ``struct``,
``sys`` and ``zlib``), so the grader needs nothing installed. The
program makes no network call, reads no clock and rolls no dice, so
every run writes exactly the same bytes.

    MAKEFUN_OUTPUT_DIR=/tmp/kitten-out python3 main.py
    python3 main.py --out-dir /tmp/kitten-out
    python3 main.py --verify-only

A good run exits 0 and prints where the picture went, its size and
its SHA-256. A bad picture, a missing file or an unwritable folder
is reported on stderr and the run exits 1.
"""

import hashlib
import os
import struct
import sys
import zlib

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EDGE = 1024
SIZE_LIMIT = 1 << 20
PICTURE = "entry.png"
FALLBACK_DIR = "/output"


def fail(message):
    """Write a failure to stderr and hand back exit code 1."""
    sys.stderr.write("error: %s\n" % message)
    return 1


def check_png(data):
    """Walk a PNG blob and return its (width, height).

    Every chunk is visited in order and its stored CRC-32 is
    compared with the CRC-32 computed over the chunk. The first
    chunk must be a 13-byte IHDR, the last an IEND, and nothing may
    follow the IEND. The IDAT data is then decompressed to prove it
    really is the picture it claims to be: the raw scanlines must
    be exactly ``height`` rows of one filter byte plus ``width``
    samples, sized from the IHDR colour type and bit depth. Any
    flipped byte in any chunk is caught.
    """
    if len(data) < 8 or data[:8] != PNG_SIGNATURE:
        raise ValueError("not a PNG file")
    offset = 8
    chunks = set()
    width = height = None
    depth = colour = None
    idat = bytearray()
    while offset < len(data):
        if offset + 8 > len(data):
            raise ValueError("truncated chunk header")
        size = struct.unpack(">I", data[offset:offset + 4])[0]
        kind = data[offset + 4:offset + 8]
        end = offset + 12 + size
        if end > len(data):
            raise ValueError("truncated %s chunk"
                             % kind.decode("latin-1"))
        expected = struct.unpack(">I", data[end - 4:end])[0]
        actual = zlib.crc32(data[offset + 4:end - 4]) & 0xFFFFFFFF
        if actual != expected:
            raise ValueError("%s chunk CRC does not match"
                             % kind.decode("latin-1"))
        if offset == 8:
            if kind != b"IHDR" or size != 13:
                raise ValueError("first chunk is not a 13-byte IHDR")
            (width, height, depth, colour, _comp, _filt,
             _lace) = struct.unpack(">IIBBBBB", data[offset + 8:offset + 21])
        if kind == b"IDAT":
            idat.extend(data[offset + 8:offset + 8 + size])
        chunks.add(kind)
        offset = end
        if kind == b"IEND":
            if offset != len(data):
                raise ValueError("trailing data after IEND chunk")
            break
    else:
        raise ValueError("PNG does not end with an IEND chunk")
    if b"IHDR" not in chunks or b"IEND" not in chunks:
        raise ValueError("PNG is missing IHDR or IEND")
    if not idat:
        raise ValueError("PNG has no IDAT data")
    per_pixel = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}.get(colour)
    if per_pixel is None:
        raise ValueError("unknown PNG colour type %d" % colour)
    sample_bytes = (depth * per_pixel + 7) // 8
    raw = zlib.decompress(bytes(idat))
    wanted = height * (1 + width * sample_bytes)
    if len(raw) != wanted:
        raise ValueError("IDAT data decompresses to %d bytes, expected %d"
                         % (len(raw), wanted))
    return width, height


def load_picture():
    """Read entry.png from beside this script and gate it."""
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, PICTURE)
    with open(path, "rb") as handle:
        blob = handle.read()
    if len(blob) > SIZE_LIMIT:
        raise ValueError("%s is %d bytes, over the 1 MiB limit"
                         % (PICTURE, len(blob)))
    width, height = check_png(blob)
    if (width, height) != (EDGE, EDGE):
        raise ValueError("%s is %dx%d, expected %dx%d"
                         % (PICTURE, width, height, EDGE, EDGE))
    return path, blob


def parse_args(argv):
    """Return (out_dir, verify_only) from the command line."""
    out_dir = None
    verify_only = False
    index = 0
    while index < len(argv):
        arg = argv[index]
        if arg == "--verify-only":
            verify_only = True
        elif arg == "--out-dir":
            index += 1
            if index >= len(argv):
                raise ValueError("--out-dir needs a directory after it")
            out_dir = argv[index]
        elif arg.startswith("--out-dir="):
            out_dir = arg.split("=", 1)[1]
            if out_dir == "":
                raise ValueError("--out-dir needs a non-empty directory")
        elif arg in ("-h", "--help"):
            print(__doc__)
            sys.exit(0)
        else:
            raise ValueError("unknown argument: %s" % arg)
        index += 1
    return out_dir, verify_only


def output_folder(flag_dir):
    """Where the picture goes: the flag, the env var, or /output."""
    if flag_dir:
        return flag_dir
    env_value = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_value is not None:
        if env_value == "":
            raise ValueError("MAKEFUN_OUTPUT_DIR is set but empty")
        return env_value
    return FALLBACK_DIR


def main(argv):
    try:
        flag_dir, verify_only = parse_args(argv)
        path, blob = load_picture()
    except (OSError, ValueError) as problem:
        return fail(str(problem))
    digest = hashlib.sha256(blob).hexdigest()
    if verify_only:
        print("verified %s: %d bytes, sha256=%s"
              % (path, len(blob), digest))
        return 0
    try:
        folder = output_folder(flag_dir)
        os.makedirs(folder, exist_ok=True)
        target = os.path.join(folder, PICTURE)
        with open(target, "wb") as handle:
            handle.write(blob)
        with open(target, "rb") as handle:
            if handle.read() != blob:
                raise ValueError("wrote %s but the bytes differ" % target)
    except (OSError, ValueError) as problem:
        return fail(str(problem))
    width, height = check_png(blob)
    print("wrote %s: %dx%d, %d bytes, sha256=%s"
          % (target, width, height, len(blob), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
