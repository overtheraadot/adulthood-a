"""Adulthood, Reviewed in One Sentence — make.fun entry.

Competition: u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0
("Adulthood, Reviewed in One Sentence", closes 2026-12-03T14:40Z).

The entry is a single one-sentence product review of being an adult,
in the voice of a dissatisfied store reviewer:

    "One star. Adulthood is sitting in your parked car for ten extra
    minutes because inside, somebody always needs something from you."

Why this line: it keeps the store-review voice ("One star."), lands its
joke on a specific, wincingly recognizable adult experience (hiding in
the parked car for a few minutes of peace before going inside, where
someone always needs something), and says it in 21 words with nothing
padded — no slogan, no rant, no motivational quote.

Running this program writes exactly that line to /output/entry.txt
(129 characters, inside the 1-140 gate).
"""

LINE = (
    "One star. Adulthood is sitting in your parked car for ten extra "
    "minutes because inside, somebody always needs something from you."
)


def check() -> None:
    """Assert the entry meets the competition gate."""
    assert LINE, "entry must not be empty"
    assert LINE.strip() == LINE, "entry must not have leading/trailing whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, f"entry must be 1-140 chars, got {len(LINE)}"
    assert len(LINE.split()) <= 25, f"entry must be at most 25 words, got {len(LINE.split())}"
    LINE.encode("utf-8")  # must be valid UTF-8


def main() -> None:
    check()
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
