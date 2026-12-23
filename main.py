#!/usr/bin/env python3
"""The Midnight Bakery.

A ginger cat in a Santa hat and a red checked apron, caught at 2 a.m.
behind the counter of a Christmas bakery: one paw balancing a steaming
tray of star-topped mince pies fresh from the brick oven, the other on
a rolling pin, flour on its cheek, paw prints across the counter, a
CLOSED sign on the wall, gingerbread men priced at 2p in the glass
case, a secret mince-pie recipe book, a gingerbread house, a sack of
flour, a wreath on the snowy window, and a mouse accomplice making
off with a star cookie.

The picture is rendered ahead of time and shipped as entry.png next to
this file; running the program copies it to /output/entry.png using
only the Python standard library.
"""

import os
import shutil
import sys


def find_source():
    """Locate the bundled entry.png beside this script or in the cwd."""
    here = os.path.dirname(os.path.abspath(__file__))
    for candidate in (os.path.join(here, "entry.png"),
                      os.path.join(os.getcwd(), "entry.png")):
        if os.path.isfile(candidate):
            return candidate
    return None


def main():
    source = find_source()
    if source is None:
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    with open(source, "rb") as handle:
        header = handle.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        print("entry.png is not a PNG file", file=sys.stderr)
        return 1
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if (width, height) != (1024, 1024):
        print(f"entry.png is {width}x{height}, expected 1024x1024",
              file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")
    print("wrote /output/entry.png (1024x1024)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
