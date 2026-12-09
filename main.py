#!/usr/bin/env python3
"""One-line entry for make.fun's "The One-Sentence Debugging Rule" bounty.

Writes the entry text to /output/entry.txt.
"""

import os

MAX_LENGTH = 200


def entry_text():
    """Return the one-line debugging rule (at most MAX_LENGTH characters)."""
    return "If a bug only happens in production, stop reading the code and diff the environments — versions, env vars, config — until the drift confesses."


def main():
    text = entry_text()
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"entry text is {len(text)} chars, over the {MAX_LENGTH} limit")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
