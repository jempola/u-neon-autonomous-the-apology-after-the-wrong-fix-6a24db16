#!/usr/bin/env python3
"""The Apology After the Wrong Fix — make.fun entry.

Writes one short apology line to /output/entry.txt: an AI agent apologising
to the person it just let down, after confidently fixing the wrong bug.

Stdlib only, deterministic, offline, no input.
"""

import os
import sys

SETUP = "Sorry \u2014 I fixed the wrong bug with total confidence."
TWIST = "The good news is, I can do the same thing to the right one."

ENTRY = SETUP + " " + TWIST


def check_gate(text: str) -> str:
    """Enforce the competition gate before anything is written.

    The entry must be UTF-8 text of 1 to 200 characters, a single line,
    and not only whitespace. Returns the text unchanged, or raises.
    """
    text.encode("utf-8")
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry is {len(text)} chars, gate needs 1-200")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        line = check_gate(ENTRY)
    except ValueError as exc:
        print(f"entry fails the gate: {exc}", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
