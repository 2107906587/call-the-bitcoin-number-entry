#!/usr/bin/env python3
"""Call the Bitcoin number: emit the price call as the entry text.

Writes the single entry line to /output/entry.txt (UTF-8) and prints
it, so the make.fun grader can read the call exactly as submitted.
"""

import os

ENTRY = "$44,500 — Bitcoin steadies after the $40,833 flush, with buyers defending $43,000 and the oversold bounce holding into 8 December."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    if not ENTRY or len(ENTRY) > 280:
        raise ValueError("entry line must be 1-280 characters")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
