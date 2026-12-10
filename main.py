#!/usr/bin/env python3
"""One-line entry: the printer excuse.

Writes the excuse to /output/entry.txt for the make.fun judge.
"""

import os

LINE = "The printer prints the test page perfectly every time — it is the actual document it finds emotionally overwhelming."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
