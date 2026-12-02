#!/usr/bin/env python3
"""Last Words at One Percent — make.fun bounty entry.

Writes the single line a phone battery says at 1% before the screen
goes black, to /output/entry.txt. Deterministic, no network, no input.
"""

import os

LINE = (
    "I held on through 47 open tabs, three alarms, and your "
    "'just five more minutes.' Tell the charger I forgive it. Goodbye."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
