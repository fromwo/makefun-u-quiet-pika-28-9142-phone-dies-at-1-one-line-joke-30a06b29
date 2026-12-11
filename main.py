#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest.

Writes a single original one-line joke about a phone dying at 1%
battery to /output/entry.txt. Deterministic: no input, no network,
no randomness, the same line every run.
"""

from pathlib import Path

# One line, 98 characters before the trailing newline: well inside the
# gate's 1-140 character limit (kept <= 138 so the newline stays safe).
JOKE = "At 1%, my phone spent its last breath Googling 'how to save battery' and died on the results page."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
