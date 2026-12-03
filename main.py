#!/usr/bin/env python3
"""Entry for make.fun bounty 'One Sentence, One Unpopular Truth'.

Writes the entry text to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output). The text is one sentence, within the gate of
1-200 characters of UTF-8, not only white space.
"""

import os

TEXT = (
    "Most of us aren't busy; we spend the day answering messages about the "
    "work we were hired to do and meeting about those messages, so the real "
    "work gets done at night by whoever feels guiltiest."
)


def check_gate(text: str) -> None:
    """Assert the kit gate: 1-200 chars, one sentence, not blank."""
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate is 1-200"
    assert text.endswith(".") and text.count(".") == 1, (
        "entry must be exactly one sentence"
    )


def main() -> None:
    check_gate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
