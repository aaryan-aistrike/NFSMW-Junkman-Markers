#!/usr/bin/env python3
"""Fill every Career marker slot in an NFS Most Wanted (2005, PC) save with
Junkman (performance) markers, then fix the save's MD5 checksum.

The game must be fully closed. A .bak copy of the save is written first.

Usage:
  python refill_markers.py <path-to-save> [--types 1,2,3,4,5,6,7]
"""
import hashlib
import shutil
import sys

MAGIC = b"20CM"
CHECKSUM_START = 0x34
SLOTS_START = 0x5738
SLOT_SIZE = 12
SLOT_COUNT = 63


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--types")]
    if not args:
        print(__doc__)
        sys.exit(1)
    types = [1, 2, 3, 4, 5, 6, 7]
    for i, a in enumerate(sys.argv):
        if a.startswith("--types"):
            val = a.split("=", 1)[1] if "=" in a else sys.argv[i + 1]
            types = [int(x, 0) for x in val.split(",")]
            args = [x for x in args if x != val]
    path = args[0]

    data = bytearray(open(path, "rb").read())
    if data[:4] != MAGIC:
        sys.exit("Not an NFS Most Wanted save (missing 20CM magic).")
    if hashlib.md5(data[CHECKSUM_START:-16]).digest() != data[-16:]:
        sys.exit("Existing checksum is invalid; refusing to edit.")
    end = SLOTS_START + SLOT_SIZE * SLOT_COUNT
    for off in range(SLOTS_START, end, SLOT_SIZE):
        rec = data[off:off + SLOT_SIZE]
        if rec != bytes(SLOT_SIZE) and (rec[0] != 0 or rec[9] != 1):
            sys.exit(f"Unexpected data at 0x{off:X}; offsets may differ for this version.")

    shutil.copy2(path, path + ".bak")
    for i, off in enumerate(range(SLOTS_START, end, SLOT_SIZE)):
        t = types[i % len(types)]
        data[off:off + SLOT_SIZE] = bytes([0, t, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0])
    data[-16:] = hashlib.md5(data[CHECKSUM_START:-16]).digest()
    open(path, "wb").write(data)
    print(f"Filled {SLOT_COUNT} slots with types {types}. Backup: {path}.bak")


if __name__ == "__main__":
    main()
