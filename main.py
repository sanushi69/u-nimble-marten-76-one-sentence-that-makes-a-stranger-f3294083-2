#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single warm, witty sentence to /output/entry.txt.
"""

import os

SENTENCE = (
    "Somewhere, a dog you've never met is already wagging its tail at the "
    "thought of you, and frankly, dogs are excellent judges of character."
)


def main():
    os.makedirs("/output", exist_ok=True)
    text = SENTENCE.strip()
    # Mirror the sealed gate: 1-280 chars, one sentence, no links/addresses.
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert "http" not in text and "://" not in text, "entry must contain no links"
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
