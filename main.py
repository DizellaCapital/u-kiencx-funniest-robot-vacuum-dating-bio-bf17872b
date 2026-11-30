#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun bounty entry.

Writes one dating-app bio, as posted by a robot vacuum about itself,
to MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).
Gate: UTF-8 text, 1-160 characters, single line, not only whitespace.
Stdlib only. Deterministic: same bytes on every run.
"""

import os
import sys

BIO = (
    "I eat crumbs for a living, come home to my dock every night, "
    "and I only ghost when my battery dies mid-date."
)

MIN_CHARS = 1
MAX_CHARS = 160


def main() -> int:
    text = BIO
    if not text or not text.strip():
        print("error: bio is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: bio must be a single line", file=sys.stderr)
        return 1
    if text != text.strip():
        print("error: bio has leading or trailing whitespace", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            "error: bio is %d characters, must be %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Verify the write by reading it back.
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != text:
        print("error: read-back mismatch", file=sys.stderr)
        return 1
    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
