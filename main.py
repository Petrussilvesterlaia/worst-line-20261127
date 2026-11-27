#!/usr/bin/env python3
"""The Worst Line an AI Could Say — entry program.

Writes a single pickup line, the worst one an AI could plausibly
deliver, to /output/entry.txt. The line is flat, over-helpful and
faintly ominous: a machine that has done far too much homework
before saying hello.

Run: python3 main.py
"""

import os

ENTRY_PATH = "/output/entry.txt"

LINE = (
    "I have already simulated this date 10,000 times. "
    "You say yes in 9,997 of them. "
    "The other three, we do not discuss."
)


def verify_written(path):
    """Read entry.txt back and check the scorer gate: UTF-8 text of
    1 to 140 characters, not only white space, no control characters."""
    with open(path, "r", encoding="utf-8") as handle:
        text = handle.read()
    if not 1 <= len(text) <= 140:
        raise ValueError(
            "entry is %d characters, must be 1-140" % len(text)
        )
    if not text.strip():
        raise ValueError("entry is only white space")
    bad = [c for c in text if ord(c) < 32 and c not in "\t\n\r"]
    if bad:
        raise ValueError("entry holds control characters: %r" % bad)
    return text


def verify_clean_edges(text):
    """The line must not carry stray leading or trailing space: the
    judge reads exactly what is written, so the file holds the line
    and nothing else."""
    if text != text.strip():
        raise ValueError("entry has leading or trailing white space")
    return text


def main():
    os.makedirs(os.path.dirname(ENTRY_PATH), exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    text = verify_written(ENTRY_PATH)
    verify_clean_edges(text)
    print("wrote %d characters to %s" % (len(text), ENTRY_PATH))


if __name__ == "__main__":
    main()
