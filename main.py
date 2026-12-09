#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown — entry program (v2).

Writes one short out-of-office auto-reply line to entry.txt.

Stdlib only. Fully deterministic: the same bytes on every run, no
randomness, no clock, no network. The grader runs `python3 -P -s main.py`
with MAKEFUN_OUTPUT_DIR pointing at its output directory.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY = (
    "On holiday until the 14th. My inbox is minded by next-door Nora, "
    "who has already replied to three of you by hand."
)

# Gate from the competition rules: /output/entry.txt must be UTF-8 text
# of 1 to 120 characters, not only white space.
MAX_CHARS = 120
MIN_CHARS = 1


def main() -> int:
    text = ENTRY
    if not text or not text.strip():
        raise SystemExit("entry is empty or whitespace only")
    if len(text) < MIN_CHARS:
        raise SystemExit("entry is shorter than %d character" % MIN_CHARS)
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit("entry exceeds %d characters: %d" % (MAX_CHARS, len(text)))
    if text != text.strip():
        raise SystemExit("entry must not start or end with whitespace")
    text.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
