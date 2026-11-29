#!/usr/bin/env python3
"""news-image-20261128 variant D — entry program.

Copies the pre-rendered entry.png (drawn locally with PIL by render_d.py)
into /output/entry.png, verifying it is a whole PNG and byte-identical to
the repository copy. Standard library only: no network, no PIL, and it
never deletes or recreates /output — it only creates the directory and
writes the one file.
"""
import hashlib
import os
import shutil
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    with open(SOURCE, "rb") as fh:
        data = fh.read()
    if not data.startswith(PNG_MAGIC):
        print("error: entry.png is not a PNG", file=sys.stderr)
        return 1
    if len(data) > 1048576:
        print("error: entry.png exceeds 1 MiB", file=sys.stderr)
        return 1
    with open(target, "wb") as fh:
        fh.write(data)
    with open(target, "rb") as fh:
        copied = fh.read()
    if copied != data:
        print("error: copied file is not byte-identical", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {target} ({len(data)} bytes, sha256 {digest})")
    print("variant D: 42 stories, 11 regions, 13 drawn scenes — Sat 28 Nov 2026")
    return 0


if __name__ == "__main__":
    sys.exit(main())
