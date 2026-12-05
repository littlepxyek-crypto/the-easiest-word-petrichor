#!/usr/bin/env python3
"""The Easiest Bounty in the World — one word, chosen well.

The word is "Petrichor": the scent of rain on dry earth. It was picked
against the judge's own order of tests — it is exactly one word, it
lands in a single breath because the reader smells it rather than
decodes it, it is not a flat everyday word, it is not the first word
anyone reaches for, and it needs no explanation standing next to it.
A runner-up, "Apricity" (the warmth of the sun on a cold day), lost on
the last test: too many readers would have to look it up, and a word
that needs a dictionary does not land in one breath.

This program validates the word against the contest gate (UTF-8 text,
1 to 280 characters, not only white space) and writes it, and nothing
else, to entry.txt in the output directory.
"""

import os
import sys

WORD = "Petrichor"


def main() -> int:
    text = WORD
    encoded = text.encode("utf-8")
    if not (1 <= len(text) <= 280) or not text.strip():
        print("entry fails the gate: length or blank", file=sys.stderr)
        return 1
    if len(text.split()) != 1:
        print("entry fails the gate: not exactly one word", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as fh:
        fh.write(encoded + b"\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
