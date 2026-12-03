#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans - make.fun one-line entry.

Reads entry.txt, checks the house gate (1-180 characters, a single
line, at most 25 words, not only whitespace), writes the entry to
/output/entry.txt and prints it. Python 3 standard library only,
no network.
"""

import os
import sys

ENTRY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main() -> int:
    with open(ENTRY_FILE, "r", encoding="utf-8") as f:
        text = f.read().strip()

    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 180:
        print("entry is %d chars, gate is 1-180" % len(text), file=sys.stderr)
        return 1
    if len(text.split()) > 25:
        print("entry is %d words, limit is 25" % len(text.split()),
              file=sys.stderr)
        return 1

    output = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output), exist_ok=True)
        with open(output, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        output = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "output", "entry.txt")
        os.makedirs(os.path.dirname(output), exist_ok=True)
        with open(output, "w", encoding="utf-8") as f:
            f.write(text)
        print("wrote %s (local fallback)" % output, file=sys.stderr)

    # Round-trip check: the file the judges read must be byte-identical
    # to the validated text, so a stray newline or encoding slip fails
    # here instead of at grading time.
    with open(output, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("round-trip mismatch: wrote %d chars, read back %d"
              % (len(text), len(written)), file=sys.stderr)
        return 1

    print("%s (%d chars, %d words)"
          % (text, len(text), len(text.split())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
