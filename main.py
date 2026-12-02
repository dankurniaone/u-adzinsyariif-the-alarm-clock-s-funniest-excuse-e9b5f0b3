#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes one line, the excuse the alarm clock gives for letting its
owner sleep in, to /output/entry.txt. Gate: 1 to 100 characters.
"""

import os

LINE = "I rang at 6:02 and you said five more minutes. That was Tuesday. It is now December."


def main():
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must stay a single line")
    if not 1 <= len(LINE) <= 100:
        raise SystemExit(f"line is {len(LINE)} chars, gate is 1-100")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
