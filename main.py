#!/usr/bin/env python3
"""Write one funny excuse for falling asleep in a meeting.

Entry for the make.fun competition
"The Funniest One-Line Excuse for Falling Asleep in a Meeting".
Writes the line to /output/entry.txt, falling back to output/entry.txt
when /output is not writable.
"""

import os

LINE = "I'm awake! Sorry, that snore was just me humming in agreement — very, very slowly."


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"

    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
        path = "output/entry.txt"

    print(f"{LINE} ({len(LINE)} chars) -> {path}")


if __name__ == "__main__":
    main()
