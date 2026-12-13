#!/usr/bin/env python3
"""Funniest one-line review of being human.

Writes a single-sentence product review of the human experience,
closing with a star rating, to /output/entry.txt.

Entry for make.fun bounty
u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b.
"""

import os
import re

# The review must close with a star rating of one to five stars that is
# part of the joke (judge brief, criterion 3) — "7 stars." must never pass.
STAR_RATING_RE = re.compile(r"\b([1-5]) stars?\.$")

REVIEW = (
    "Gorgeous graphics, random spawn point, and an eighteen-year "
    "tutorial that never once explains the controls. 2 stars."
)

OUTPUT_PATH = "/output/entry.txt"


def check_gate(text: str) -> None:
    """Fail loudly if the review ever stops meeting the entry gate.

    The gate requires UTF-8 text of 1 to 180 characters, a single
    sentence of 25 words or fewer, closing with a star rating.
    """
    assert 1 <= len(text) <= 180, f"review is {len(text)} chars, gate allows 1-180"
    assert "\n" not in text, "review must be a single line"
    assert text == text.strip(), "review must have no leading/trailing whitespace"
    assert len(text.split()) <= 25, "review must be 25 words or fewer"
    assert STAR_RATING_RE.search(text), (
        "review must close with a star rating of 1 to 5 stars"
    )


def main() -> None:
    check_gate(REVIEW)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
