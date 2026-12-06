#!/usr/bin/env python3
"""make.fun entry: Your Cat's Name and Why It's Called That: One Line.

Writes the head-to-head panel-winning one-liner (v03) to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no input.
The /output directory is created if missing and never deleted.
"""

import os

ENTRY = (
    "We call him Sock because he's stolen forty-one single socks "
    "since March, and he guards the pile under the bed like it's rent."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
