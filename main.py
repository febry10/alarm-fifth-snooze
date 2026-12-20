#!/usr/bin/env python3
"""Entry for "The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze".

Writes exactly one line of text -- the alarm clock's message to its owner
after the fifth snooze -- to /output/entry.txt.

Why the line works: it stacks two concrete morning details in a deadpan
alarm-clock voice -- the 8 AM meeting starting in nine minutes, and the
blanket still winning -- so the joke lands on the exact tug-of-war every
snoozer recognises, with no generic wake-up gag and no mocking punchline.
"""

import os

# The entry line (89 chars, one line): a deadpan alarm-clock report pairing
# the 8 AM meeting nine minutes away with the blanket still winning.
ENTRY_LINE = "Fifth snooze. Your 8 AM meeting starts in nine minutes and your blanket is still winning."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
