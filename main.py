#!/usr/bin/env python3
"""Write a one-line review of my own 2026 to the output file."""

import os
import sys

REVIEW = (
    "Bought a robot vacuum in January to save 40 minutes a week; "
    "by December I was on my knees nightly, talking my socks out of "
    "its mouth like a hostage negotiator with no leverage."
)


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
