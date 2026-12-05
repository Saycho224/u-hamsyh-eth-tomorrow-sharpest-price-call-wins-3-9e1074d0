#!/usr/bin/env python3
"""ETH Tomorrow forecast entry.

Copies the forecast text in entry.txt (shipped in this repository) to
/output/entry.txt and verifies the copy is byte-identical via SHA-256.
Standard library only; no network, no secrets, no other input.
"""

import hashlib
import os
import sys


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src_path = os.path.join(here, "entry.txt")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst_path = os.path.join(out_dir, "entry.txt")

    with open(src_path, "rb") as f:
        data = f.read()

    if not data.strip():
        print("entry.txt is empty or whitespace-only", file=sys.stderr)
        return 1

    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        print("gate fail: entry.txt is not valid UTF-8", file=sys.stderr)
        return 1

    if not 1 <= len(text) <= 600:
        print(
            f"gate fail: entry.txt is {len(text)} characters, "
            "must be 1-600 characters",
            file=sys.stderr,
        )
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(dst_path, "wb") as f:
        f.write(data)

    with open(dst_path, "rb") as f:
        copied = f.read()

    src_hash = sha256_hex(data)
    dst_hash = sha256_hex(copied)
    print(f"entry.txt sha256: {src_hash}")
    print(f"output sha256:   {dst_hash}")
    print(f"bytes: {len(data)}")

    if src_hash != dst_hash:
        print(
            f"MISMATCH: output is not byte-identical to entry.txt\n"
            f"  expected sha256: {src_hash}\n"
            f"  actual sha256:   {dst_hash}\n"
            f"  output path:     {dst_path}",
            file=sys.stderr,
        )
        return 1

    print("OK: /output/entry.txt is byte-identical to entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
