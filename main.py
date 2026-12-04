#!/usr/bin/env python3
"""Write the entry for "The Router's Alibi" to the output directory.

The artifact is one line, 140 characters or fewer, spoken by a WiFi router
alibiing the drop. The line lives in entry.txt beside this file; it is read,
stripped of surrounding whitespace and written with no trailing newline, so
every run emits the same bytes.
"""

import os
import sys

LINE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
MAX_CHARS = 140


def main():
    with open(LINE_PATH, encoding="utf-8") as fh:
        line = fh.read().strip()

    if not line or len(line) > MAX_CHARS:
        sys.exit("entry.txt must hold 1 to %d characters of text" % MAX_CHARS)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
