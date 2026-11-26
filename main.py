#!/usr/bin/env python3
"""One-Line Laugh-Off entry.

Writes exactly one funny line to /output/entry.txt.

The joke: a life coach who charges a fortune to "find yourself"
and then confesses he lost you somewhere around the second invoice.
Setup, price, and punchline all in one sentence, with the twist
landing on the last word.
"""

import os

JOKE = (
    "My life coach charged me $500 to find myself, "
    "then admitted he'd lost me somewhere around the second invoice."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = JOKE.strip()
    # Gate guard: exactly one line, 1-200 chars, no stray whitespace.
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    if not text or len(text) > 200:
        raise ValueError("entry must be 1-200 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
