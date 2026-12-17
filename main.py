#!/usr/bin/env python3
"""Emit the pillow's alibi as a single deterministic line.

The destination defaults to /output/entry.txt; setting OUTPUT_DIR
redirects the file for a local check without changing its bytes.
"""

import os
import sys

ENTRY = (
    "You mumbled your ex's name all night and begged me to keep it secret, "
    "so I stayed silent — right through your alarm. Blame me and I talk."
)
MAX_CHARS = 280


def check(text):
    """Return a problem description, or None when the line is acceptable."""
    if not 1 <= len(text) <= MAX_CHARS:
        return "entry length is outside 1-280 characters"
    if "\n" in text or "\r" in text:
        return "entry must stay on one line"
    if text != text.strip() or not text:
        return "entry must not carry surrounding whitespace"
    if "  " in text:
        return "entry must not contain doubled spaces"
    return None


def main():
    problem = check(ENTRY)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
