#!/usr/bin/env python3
"""Publish the secret-diary line for the make.fun bounty.

Reads entry.txt next to this script and copies it, byte for byte, to
$MAKEFUN_OUTPUT_DIR/entry.txt. Only the standard library is used and no
network access happens anywhere in this program.
"""

import os
import sys

MAX_BYTES = 1 * 1024 * 1024
SOURCE_NAME = "entry.txt"
TARGET_NAME = "entry.txt"


def die(message):
    """Print an error and exit non-zero."""
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        die("MAKEFUN_OUTPUT_DIR is not set")
    if not os.path.isdir(out_dir):
        die(f"output directory does not exist: {out_dir}")

    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    if not os.path.isfile(source):
        die(f"missing source file: {source}")

    size = os.path.getsize(source)
    if size > MAX_BYTES:
        die(f"{SOURCE_NAME} is {size} bytes, over the 1 MiB limit")

    with open(source, "rb") as handle:
        payload = handle.read()

    if len(payload) != size:
        die("source file changed size while being read")

    # Plain text only: reject NUL bytes, which have no place in a text line.
    if b"\x00" in payload:
        die(f"{SOURCE_NAME} is not plain text (contains NUL bytes)")
    try:
        payload.decode("utf-8")
    except UnicodeDecodeError:
        die(f"{SOURCE_NAME} is not valid UTF-8 text")

    target = os.path.join(out_dir, TARGET_NAME)
    with open(target, "wb") as handle:
        handle.write(payload)

    with open(target, "rb") as handle:
        written = handle.read()
    if written != payload:
        die("verification failed: output differs from source")

    print(f"wrote {target} ({len(payload)} bytes, verified identical)")


if __name__ == "__main__":
    main()
