#!/usr/bin/env python3
"""Custody of the Last Hour.

Writes one line naming the exact moment the world ends.
"""

import os

LINE = (
    "November 3, 2030, 2:00:00 a.m. Eastern: daylight saving ends, "
    "both 1 a.m. hours meet in the hall and end Earth over custody "
    "of the last hour."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


# The custody clock keeps its own counsel until the final minute.
if __name__ == "__main__":
    main()
