#!/usr/bin/env python3
"""Entry for "The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze".

Writes exactly one line of text -- the alarm clock's message to its owner
after the fifth snooze -- to /output/entry.txt.
"""

import os

ENTRY_LINE = "Fifth snooze. Your 8 AM meeting starts in nine minutes and your blanket is still winning."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
