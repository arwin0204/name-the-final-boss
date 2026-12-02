#!/usr/bin/env python3
"""Name the Final Boss — make.fun entry (program/v1).

Writes one original final-boss name to entry.txt.

The name was chosen against the judge brief in RULES.txt:
  1. one original name, one to three words and nothing else;
  2. epic when spoken aloud, like a last encounter's title;
  3. memorable — a player can repeat it days later;
  4. fits a final boss — hints at scale, power and menace
     without explaining itself;
  5. fresh — a title of its own, not a blend of familiar
     fantasy or sci-fi name parts.

"The Hollow Sovereign" is three words: a ruler whose kingdom
is gone, whose crown is empty, and who is still standing at
the end of the world. It says nothing about how the fight
goes — only that this is the last thing standing between the
player and the end.

The program is fully deterministic: it writes the same fixed
name on every run, with no randomness, no network access and
no input files. It validates the gate itself before writing:
the entry must be UTF-8 text of 1 to 60 characters and not
only whitespace.
"""

import os
import sys

# The entry: one final-boss name, nothing else.
BOSS_NAME = "The Hollow Sovereign"

# The gate (RULES.txt): /output/entry.txt must be UTF-8 text
# of 1 to 60 characters, not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 60


def validate_gate(text):
    """Check the entry against the gate; raise ValueError if it fails."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # One name on one line: no line breaks or control characters.
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("entry must be a single line with no control characters")
    # Must round-trip as UTF-8.
    text.encode("utf-8")
    return True


def output_dir():
    """Entry output directory: $MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    validate_gate(BOSS_NAME)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(BOSS_NAME)
    # Re-read and re-validate what was actually written, so a
    # silent write problem cannot slip through.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    validate_gate(written)
    if written != BOSS_NAME:
        raise ValueError("written entry does not match the chosen name")
    print("Wrote %d characters to %s: %s" % (len(written), path, written))
    return 0


if __name__ == "__main__":
    sys.exit(main())
