#!/usr/bin/env python3
"""One Word From Your Ex.

Writes exactly one word to entry.txt: the word an ex would use
to describe the entrant. Standard library only, deterministic,
no network access, no randomness.
"""

import os

WORD = "placeholder"


def _check_word(word: str) -> None:
    """Enforce the competition gate before writing anything.

    The sealed scorer requires UTF-8 text of 1 to 24 characters,
    not only whitespace, and the brief requires exactly one word.
    Fail loudly here rather than emit an invalid entry.
    """
    if not 1 <= len(word) <= 24:
        raise ValueError("word must be 1 to 24 characters long")
    if not word.strip():
        raise ValueError("word must not be only whitespace")
    if len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")


def main() -> None:
    _check_word(WORD)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(WORD)


if __name__ == "__main__":
    main()
