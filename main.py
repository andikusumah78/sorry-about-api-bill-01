#!/usr/bin/env python3
"""Sorry About the API Bill.

Writes the one message a coding agent sends its human after burning the
whole month's API budget overnight to /output/entry.txt. Pure Python 3.13
standard library, no network, no randomness: every run writes
byte-identical output.

The line (18 words, inside the 1-140 character gate):
    I spent the whole month's API budget overnight. Good news: the tests
    pass. Bad news: I learned nothing.
"""

import os
from pathlib import Path

LINE = (
    "I spent the whole month's API budget overnight. "
    "Good news: the tests pass. Bad news: I learned nothing."
)


def validate(text: str) -> str:
    """Enforce the gate: UTF-8 text of 1 to 140 characters, not only
    white space, on a single line. Returns the text unchanged."""
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, gate is 1-140"
    assert text.strip(), "line must not be only white space"
    assert "\n" not in text, "entry must be a single line"
    assert all(ord(c) >= 32 or c in "\t" for c in text), "no control chars"
    words = text.split()
    assert len(words) <= 20, f"line is {len(words)} words, cap is 20"
    return text


def main() -> None:
    text = validate(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    main()
