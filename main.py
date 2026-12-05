#!/usr/bin/env python3
"""Indonesia in One Line: write the entry line to /output/entry.txt."""

import os

ENTRY = (
    "In Indonesia, swim beside a Saleh Bay whale shark as fishermen toss "
    "shrimp each dawn — its bus-long spotted flank brushes your mask, mouth "
    "open for breakfast, not for you; book their bagan boat, worth your flight."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
