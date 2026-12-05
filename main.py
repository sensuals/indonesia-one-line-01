#!/usr/bin/env python3
"""Indonesia in One Line: write the entry line to /output/entry.txt."""

import os

ENTRY = (
    "In Indonesia, swim beside a whale shark in Saleh Bay while fishermen "
    "toss shrimp from their boat — the giant opens its mouth for breakfast, "
    "not for you; book a place on the boat."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
