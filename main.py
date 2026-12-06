#!/usr/bin/env python3
"""make.fun entry: Your Cat's Name and Why It's Called That: One Line.

Writes the tournament-winning one-liner to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no input.
The /output directory is created if missing and never deleted.
"""

import os

ENTRY = (
    "We call him Tuesday because the shelter wrote it on his card "
    "on a Tuesday, and 2,555 mornings later he still hasn't learned "
    "another name."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
