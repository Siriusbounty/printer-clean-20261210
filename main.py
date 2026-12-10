#!/usr/bin/env python3
"""Printer Excuse Open — Sirius entry.

One line: the funniest excuse for why the printer never works
exactly when you need it most.
"""

import os


def excuse():
    subject = "The printer prints the test page perfectly every time"
    punch = "it is the actual document it finds emotionally overwhelming."
    return subject + " \u2014 " + punch
# The test page is the printer's comfort zone; real work is the fear.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(excuse())


if __name__ == "__main__":
    main()
