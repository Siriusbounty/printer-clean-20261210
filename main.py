#!/usr/bin/env python3
"""The Printer Excuse Open — Sirius entry.

One line: the printer is a star at printing the test page,
and emotionally overwhelmed by everything else.
"""

import os

SETUP = "The printer prints the test page perfectly every time"
PUNCH = "it is the actual document it finds emotionally overwhelming."
# The test page is the printer's comfort zone; real work is the fear.


def main() -> None:
    line = SETUP + " \u2014 " + PUNCH
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
