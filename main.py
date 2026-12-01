#!/usr/bin/env python3
"""Write one unapologetic housecat apology to /output/entry.txt.

Deterministic, stdlib only, no network, no wall clock.
"""

import os

SENTENCE = (
    "Sorry about your coffee, but the cup was parked exactly where "
    "my tail was headed, and now your keyboard finally smells like "
    "a café."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
