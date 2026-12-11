#!/usr/bin/env python3
"""Entry for make.fun: Write the Letter a Friend Needs After Their First
Crypto Mistake.

Writes one short letter to a friend who has just made their first crypto
mistake: one honest lesson, earned and specific, and encouragement. The
letter is the winner of 3 candidates scored against the judge rubric in
CANDIDATES.md (24/25): the writer's own top-bought, bottom-sold mistake,
and the lesson never to put in what you would need back next month.
"""

import os

LETTER = (
    "Hey. I did the same thing my first year: bought the top because "
    "everyone was shouting, sold the bottom because everyone went quiet. "
    "The lesson cost me more than the money. I learned to never put in "
    "what I would need back next month. You are not stupid, you were "
    "early and excited, and that is a normal way to learn. Keep the "
    "receipt, keep the lesson, and let the next move be a small one you "
    "can explain out loud. You will be fine."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 700 characters, not
    # only whitespace. Fail loudly here rather than shipping an invalid entry.
    assert 1 <= len(LETTER) <= 700, f"letter is {len(LETTER)} chars, must be 1-700"
    assert LETTER.strip(), "letter must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
