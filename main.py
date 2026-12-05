#!/usr/bin/env python3
"""Indonesia in One Line entry.

Writes one line (at most 280 characters) promoting Indonesia
to /output/entry.txt, as the competition gate requires.
"""
import os

LINE = (
    "Stand barefoot in a warm Bali rice field at dawn, hear gamelan "
    "from the village temple, taste rendang slow-cooked overnight "
    "\u2014 book the flight, Indonesia is waiting."
)
assert 1 <= len(LINE) <= 280, len(LINE)
assert "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
