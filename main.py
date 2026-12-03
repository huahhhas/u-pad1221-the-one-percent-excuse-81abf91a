#!/usr/bin/env python3
"""The One Percent Excuse — a laptop's final word at 1% battery.

Prints exactly one funny line and writes that same single line to
/output/entry.txt.
"""

LINE = "One percent left, and before I go: you had a charger in your bag all day. This one is on you."


def main() -> None:
    print(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
