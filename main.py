#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single doomsday prediction line to /output/entry.txt.

The prediction commits to a day and a funny reason, as the competition
asks: a leap day the universe was never built to render, so reality
blue-screens trying to draw it. Deterministic, no network, reads nothing
outside this repository.

Contract (the competition gate): /output/entry.txt must be UTF-8 text of
1 to 200 characters, a single line, not only whitespace. The line below
is 111 characters.

The entry text is checked by validate_entry() before anything is
written, so a future edit that breaks the gate fails loudly here
instead of producing an invalid entry file.
"""

import os

ENTRY = "29 February 2032: the world ends when the universe tries to render a day that shouldn't exist and blue-screens."


def validate_entry(text: str) -> str:
    """Return text unchanged if it satisfies the competition gate.

    The gate: a string of 1 to 200 characters, a single line, not only
    whitespace. Raises AssertionError otherwise.
    """
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "\n" not in text and text.strip(), "entry must be a single non-blank line"
    return text


def main() -> None:
    # Gate first: validate the entry text before writing anything.
    entry = validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
