#!/usr/bin/env python3
"""Last Words at One Percent — make.fun entry.

Writes the single dying line of a phone battery at 1% to /output/entry.txt.
No input, no network, no dependencies: one fixed string, written as UTF-8.
"""

import os

LINE = "I held 2% for an hour. You couldn't walk three feet to a charger."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
