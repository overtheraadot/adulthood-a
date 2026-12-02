#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun entry, account A.

A deterministic, stdlib-only program. It writes one product-style review
of being an adult to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The review treats childhood as a free trial that expired at 18: no terms
were ever sent, and the subscription now auto-renews forever. That is the
store-review voice the brief asks for — one star, would-not-recommend
energy — built on a specific, universal adult truth.
"""

import os
import sys
from pathlib import Path

# Sealed gate, RULES.txt: 1-160 characters, at most 25 words, one line.
CHAR_LIMIT = 160
WORD_LIMIT = 25

ENTRY = (
    "One star. The free trial ended at 18 and nobody sent the terms "
    "\u2014 would not recommend, but the subscription auto-renews forever."
)


def validate_entry(text: str) -> None:
    """Fail loudly unless the entry passes every rule in RULES.txt."""
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must fit on a single line")
    if len(text) > CHAR_LIMIT:
        raise ValueError(
            f"entry is {len(text)} characters, over the {CHAR_LIMIT} limit"
        )
    word_count = len(text.split())
    if word_count > WORD_LIMIT:
        raise ValueError(
            f"entry is {word_count} words, over the {WORD_LIMIT} limit"
        )


def emit(text: str) -> Path:
    """Write the validated entry to entry.txt and return its path."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8", newline="\n")
    return target


def main() -> int:
    validate_entry(ENTRY)
    target = emit(ENTRY)
    print(
        f"wrote {target}: {len(ENTRY)} chars, "
        f"{len(ENTRY.split())} words"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
