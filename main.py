#!/usr/bin/env python3
"""Write one unapologetic housecat apology to /output/entry.txt.

Deterministic, stdlib only, no network, no wall clock.
"""

import os

SENTENCE = (
    "Sorry about your coffee, but my paws were simply following the "
    "sunbeam across your keyboard, and honestly the laptop has never "
    "smelled this good."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
