#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes a single one-line excuse (129 characters) to entry.txt.

The excuse names the exact things that differed (Berlin timezone, a
stale cache from last Tuesday), the exact hour it broke (3 a.m.) and
the exact person watching (the client) -- the details the judge's
brief asks for, with the twist landing at the end.
Revised: present tense ("is watching") so the failure is happening
live in front of the client, not already over.
"""

import os
import sys

ENTRY = (
    "It works on my machine \u2014 mine's still on Berlin time, "
    "the cache is from last Tuesday, and the client is watching "
    "it die at 3 a.m."
)


def main() -> int:
    text = ENTRY
    if not 1 <= len(text) <= 200:
        print(f"entry must be 1-200 characters, got {len(text)}", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 for ch in text):
        print("entry must not contain control characters", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
