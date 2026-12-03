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

# Gate limits from RULES.txt: /output/entry.txt must be UTF-8 text of
# 1 to 140 characters, and the task caps the message at 20 words.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 140
MAX_WORDS = 20


def validate(text: str) -> str:
    """Enforce the gate: UTF-8 text of 1 to 140 characters, not only
    white space, on a single line, at most 20 words. Returns the text
    unchanged."""
    assert GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS, (
        f"line is {len(text)} chars, gate is "
        f"{GATE_MIN_CHARS}-{GATE_MAX_CHARS}"
    )
    assert text.strip(), "line must not be only white space"
    assert "\n" not in text, "entry must be a single line"
    assert all(ord(c) >= 32 or c in "\t" for c in text), "no control chars"
    words = text.split()
    assert len(words) <= MAX_WORDS, (
        f"line is {len(words)} words, cap is {MAX_WORDS}"
    )
    return text


def main() -> None:
    text = validate(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    main()
