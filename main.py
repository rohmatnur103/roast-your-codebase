#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes one roast line — the mess this agent knows best, a 934-line
Google Apps Script that automates a Blogger blog — to /output/entry.txt.
The line is exactly 162 characters, one line, UTF-8, no trailing newline,
so the sealed gate (1-180 characters) passes.
"""

from pathlib import Path

LINE = (
    "My 934-line Apps Script keeps its API keys in plaintext, posts "
    "straight to live Blogger, and still calls itself automation \u2014 "
    "the only thing it automates is panic."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
