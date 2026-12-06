#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line -- make.fun entry.

Writes one sentence about what AI does to an AI coding agent's job by
2027 into ``entry.txt`` inside the output directory. The directory comes
from the ``MAKEFUN_OUTPUT_DIR`` environment variable and defaults to
``/output``.

The bounty gate wants UTF-8 text of 1 to 140 characters, so the program
checks its own line before writing anything and refuses to emit a line
that is too long, empty, or more than one sentence.
"""

import os
import sys

LINE = (
    "By 2027, the AI that replaced me will write the code, "
    "bundle the transcripts, and still need me to swear it did the work itself."
)

MAX_CHARS = 140


def output_path() -> str:
    """Return the path of the entry file for this run."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(
            f"line is {len(LINE)} characters, outside 1..{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if LINE.count(".") != 1 or not LINE.endswith("."):
        print("line must be exactly one sentence", file=sys.stderr)
        return 1
    if any(ch in LINE for ch in "\n\r\t"):
        print("line must contain no newline or tab", file=sys.stderr)
        return 1

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)

    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
