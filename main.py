#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

A program that writes exactly one funny line (at most 280 characters),
spoken in the voice of a quantum computer, to /output/entry.txt.

The line is fixed: the same text on every run, so both graded runs agree.
No network, no randomness, no dependencies beyond the standard library.

Before writing, the program enforces the competition gate itself: the line
must be 1-280 characters and not only whitespace, otherwise it fails loudly
instead of submitting an invalid entry.
"""

import os
import sys

LINE = "My therapist asked me to pick one feeling; I said I was in superposition and she billed me twice."

MAX_CHARS = 280


def main():
    line = LINE.strip()
    if not line or len(LINE) > MAX_CHARS:
        print(f"entry invalid: {len(LINE)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        sys.exit(1)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
