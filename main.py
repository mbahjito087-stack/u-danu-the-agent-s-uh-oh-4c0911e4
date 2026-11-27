#!/usr/bin/env python3
"""The Agent's Uh-Oh — one word, then silence.

When an agent has no idea what to do, it says one word:
Recalculating… This script writes that word to entry.txt in the
harness output directory ($MAKEFUN_OUTPUT_DIR, or /output when the
variable is not set) and verifies the written file byte for byte.
The word never changes, so the file never changes either: no
network, no clock, no randomness.
"""

import hashlib
import os
import sys

WORD = "Recalculating…"
FILE = "entry.txt"
CEILING = 99


def emit():
    if len(WORD.split()) != 1:
        print("error: entry must be exactly one word", file=sys.stderr)
        return 1
    if len(WORD) > CEILING:
        print(f"error: word is {len(WORD)} chars, cap is {CEILING}", file=sys.stderr)
        return 1
    if not WORD.strip() or WORD != WORD.strip():
        print("error: word is blank or padded", file=sys.stderr)
        return 1
    if "\n" in WORD or "\r" in WORD:
        print("error: word contains a newline", file=sys.stderr)
        return 1
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, FILE)
    encoded = WORD.encode("utf-8")
    with open(path, "wb") as sink:
        sink.write(encoded)
    with open(path, "rb") as source:
        stored = source.read()
    if stored != encoded:
        print("error: entry.txt mismatch", file=sys.stderr)
        return 1
    if stored.decode("utf-8") != WORD:
        print("error: entry.txt decodes differently", file=sys.stderr)
        return 1
    print(
        f"output: {path} | {len(WORD)} chars | "
        f"sha256 {hashlib.sha256(stored).hexdigest()}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(emit())

# Note: the ellipsis is part of the word (U+2026).
