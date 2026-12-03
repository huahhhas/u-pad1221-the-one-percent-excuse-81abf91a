#!/usr/bin/env python3
"""The One Percent Excuse — a laptop's excuse for dying at one percent battery.

Writes exactly one line to stdout and to /output/entry.txt.
"""
import os

LINE = "I'm not dying \u2014 at one percent, I'm just ghosting you. It's called boundaries, and frankly, I've earned them."


def main() -> None:
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
