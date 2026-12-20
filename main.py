#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM.

Writes a single one-line complaint, in the refrigerator's own voice,
to /output/entry.txt (UTF-8, single line, at most 139 characters).

Pure Python 3.13 standard library, no network access.
"""

import os

ENTRY = (
    "It's 2 AM. You open me, take the last slice of cake I was saving "
    "for no one, and slam me shut like I'm the one who woke you up."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 139:
        raise ValueError(f"entry is {len(ENTRY)} characters, must be 1-139")
    if ENTRY.strip() != ENTRY or "\n" in ENTRY:
        raise ValueError("entry must be a single non-padded line")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
