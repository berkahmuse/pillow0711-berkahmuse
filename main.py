#!/usr/bin/env python3
"""Write the pillow's one-line alibi to /output/entry.txt.

OUTPUT_DIR overrides the output directory (used for local testing);
by default the entry lands at /output/entry.txt as the gate expects.
"""
import os
import sys

TEXT = (
    "You mumbled your ex's name all night and begged me to keep it secret, "
    "so I stayed silent \u2014 right through your alarm. Blame me and I talk."
)


def validate(text: str) -> str | None:
    """Return an error message if *text* breaks the entry rules, else None."""
    if not (1 <= len(text) <= 160):
        return f"entry must be 1-160 characters, got {len(text)}"
    if "\n" in text or "\r" in text or not text.strip():
        return "entry must be exactly one non-empty line"
    return None


def entry_text() -> str:
    """The final one-line entry, kept separate from the I/O below."""
    return TEXT


def main() -> int:
    error = validate(entry_text())
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
