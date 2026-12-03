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
"""

import os

ENTRY = "29 February 2032: the world ends when the universe tries to render a day that shouldn't exist and blue-screens."


def main() -> None:
    # Gate: exactly one line, 1-200 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
