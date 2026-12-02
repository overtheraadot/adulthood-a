#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun entry (account A).

Writes a one-sentence product review of being an adult to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Deterministic, stdlib only.

The review: one star, no instructions, no returns, bills that renew
themselves, and no unsubscribe button — the buyer's complaint voice
the judge brief asks for, naming the specific adult pain of recurring
bills you never signed up for.
"""

import os
import sys

# Gate from RULES.txt: 1-160 characters, at most 25 words, single line.
MAX_CHARS = 160
MAX_WORDS = 25

REVIEW = (
    "One star. No instructions, no returns, and the bills renew themselves "
    "\u2014 would not recommend, but apparently there's no unsubscribe button."
)


def check(line: str) -> None:
    """Raise unless the line passes every gate in RULES.txt."""
    if not line or not line.strip():
        raise ValueError("entry is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, over the {MAX_WORDS} limit")


def main() -> int:
    check(REVIEW)
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    print(f"wrote {path}: {len(REVIEW)} chars, {len(REVIEW.split())} words")
    return 0


if __name__ == "__main__":
    sys.exit(main())
