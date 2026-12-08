#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes one sentence (max 280 characters) meant to make a complete
stranger smile to /output/entry.txt.
Gate: UTF-8 text, 1-280 characters, not only whitespace.
"""

import os

ENTRY = (
    "You have the look of someone whose dog brags about them at the park, "
    "and having met you, I can confirm the dog is right."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
