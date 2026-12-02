#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire -- make.fun entry (program/v1).

Writes a single line (at most 199 characters) that sells sunscreen
to a vampire, to /output/entry.txt.

The pitch: a vampire has been dead for centuries and has never once
seen a sunrise. One coat of SPF 50 sunscreen buys him tomorrow's
sunrise -- the sky catches fire, not him. The line is fixed, so every
run is byte-identical: deterministic, no network, stdlib only.
"""

import os
import sys

# The entry line. Kept as one literal so the program's output is the
# line itself, nothing more. Tightened to land the twist in the last
# three words: the sky catches fire, not the buyer.
LINE = (
    "Six hundred years dead and you've never seen a sunrise. "
    "One coat of SPF 50 sunscreen, and tomorrow the sky catches "
    "fire \u2014 not you."
)

MAX_CHARS = 199
DEFAULT_OUTPUT = "/output/entry.txt"


def main() -> int:
    line = LINE.strip()
    if not line:
        print("entry line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("entry line must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            "entry line is %d characters, over the %d limit"
            % (len(line), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    out = os.environ.get("MAKEFUN_OUTPUT", DEFAULT_OUTPUT)
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # No trailing newline: the file's bytes are exactly the entry text,
    # so the gate counts the line and nothing else.
    with open(out, "w", encoding="utf-8") as handle:
        handle.write(line)
    print("wrote %d characters to %s" % (len(line), out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
