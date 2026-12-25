#!/usr/bin/env python3
"""Write this entry's single-line excuse for arriving late to work.

By default the line lands in /output/entry.txt; pass a path as the
first argument to send it somewhere else instead.
"""

import os
import sys

EXCUSE = "Ten minutes late, sorry — I muted the recording right before you called the CEO \"Dad.\" Consider us even."


def main():
    destination = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(destination))
    os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
