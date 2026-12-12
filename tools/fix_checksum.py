#!/usr/bin/env python3
"""Recompute the MD5 checksum of an NFS Most Wanted (2005, PC) save file.

The checksum is the MD5 of bytes 0x34 .. (end - 16), stored in the last 16 bytes.
A .bak copy is written next to the file before it is changed.

Usage: python fix_checksum.py <path-to-save> [--check]
"""
import hashlib
import shutil
import sys

START = 0x34


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    path = sys.argv[1]
    data = bytearray(open(path, "rb").read())
    if data[:4] != b"20CM":
        sys.exit("Not an NFS Most Wanted save (missing 20CM magic).")
    digest = hashlib.md5(data[START:-16]).digest()
    if data[-16:] == digest:
        print("Checksum already valid.")
        return
    if "--check" in sys.argv:
        print("Checksum INVALID.")
        sys.exit(2)
    shutil.copy2(path, path + ".bak")
    data[-16:] = digest
    open(path, "wb").write(data)
    print(f"Checksum fixed ({digest.hex()}). Backup: {path}.bak")


if __name__ == "__main__":
    main()
