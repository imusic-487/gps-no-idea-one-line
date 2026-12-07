#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are -- make.fun entry.

Writes one GPS one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), falling back to the repository's output/
directory only if writing to the primary location fails.

Python 3.13 standard library only; no network access.
"""

import os

SETUP = "You have reached your destination, which is a field."
PUNCH = "I have decided the field is your destination."
LINE = SETUP + " " + PUNCH

# The worn-out GPS gag the judge penalises as stale; keep the line fresh.
BANNED = ("recalculat",)


def gate(text):
    """The entry gate: non-blank, single line, 1-200 characters, fresh."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    lowered = text.lower()
    for banned in BANNED:
        if banned in lowered:
            raise ValueError("entry uses a stale GPS gag")
    return text


def write_entry():
    """Write the gated line; return the path written."""
    text = gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
    except OSError:
        fallback = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
        os.makedirs(fallback, exist_ok=True)
        path = os.path.join(fallback, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
    return path


if __name__ == "__main__":
    print(write_entry())
