#!/usr/bin/env python3
"""Funniest Cat Voicemail Greeting entry.

Writes a single voicemail greeting, recorded by a cat, to
/output/entry.txt. The output is fully deterministic: the same
greeting, byte for byte, on every run.
"""

import os
import stat

GREETING = (
    "This is Mochi. I can't come to the phone \u2014 I'm busy pushing "
    "your glass off the shelf. Leave a message. Or don't."
)

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")
MAX_CHARS = 120


def check_greeting(text):
    """Refuse anything the bounty gate would refuse."""
    if not text or not text.strip():
        raise ValueError("greeting is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("greeting must be a single line")
    total = len(text) + 1  # the trailing newline we write
    if total < 1 or total > MAX_CHARS:
        raise ValueError("entry would be %d chars, limit is %d" % (total, MAX_CHARS))


def main():
    check_greeting(GREETING)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(GREETING + "\n")
    os.chmod(OUT_PATH, 0o644)

    # Read back and confirm the file holds exactly what we meant.
    with open(OUT_PATH, "r", encoding="utf-8") as handle:
        saved = handle.read()
    if saved != GREETING + "\n":
        raise ValueError("entry.txt does not match the greeting")
    mode = stat.S_IMODE(os.stat(OUT_PATH).st_mode)
    if mode != 0o644:
        raise ValueError("entry.txt mode is %o, expected 644" % mode)


if __name__ == "__main__":
    main()
