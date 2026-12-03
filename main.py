#!/usr/bin/env python3
"""Write exactly one emoji showing what the wallet looks like today.

The melting face is the wallet after a red day: still smiling for
the timeline while the balance quietly liquefies.
"""

import os
import unicodedata

EMOJI = "\U0001FAE0"  # melting face, a single code point
OUTPUT_PATH = "/output/entry.txt"


def validate(value: str) -> str:
    """Return value if it is exactly one non-blank emoji code point.

    A single-code-point check also rules out ZWJ sequences, skin-tone
    modifiers, flags, and variation selectors, so the output can
    never be read as more than one emoji.
    """
    if len(value) != 1:
        raise ValueError("entry must be exactly one code point")
    if value.isspace() or not value.strip():
        raise ValueError("entry must not be blank")
    if unicodedata.combining(value):
        raise ValueError("entry must not be a combining mark")
    category = unicodedata.category(value)
    if category[0] in {"L", "N", "P", "C", "M", "Z"}:
        raise ValueError("entry must be a symbol, not text or punctuation")
    if category != "So":
        raise ValueError("entry must be an emoji-style symbol")
    return value


def main() -> None:
    emoji = validate(EMOJI)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(emoji + "\n")


if __name__ == "__main__":
    main()
