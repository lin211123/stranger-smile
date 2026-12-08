#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single original sentence (1-280 characters) meant to make a
complete stranger smile to /output/entry.txt.

Gate: UTF-8 text, exactly one sentence, 1-280 characters,
no links, no wallet addresses.
"""

import os

ENTRY = (
    "I don't know you, but I can tell your plants are thriving, "
    "your playlists are suspiciously good, and today has absolutely "
    "no choice but to be kind to you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
