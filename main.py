#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun entry.

Writes exactly one joke line, spoken by a GPS unit to a driver who is
completely lost, to /output/entry.txt.
"""

import os

ENTRY = (
    "In 200 metres, turn left at the garden gnome. "
    "I have marked him as a roundabout and I have no plans to correct it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
