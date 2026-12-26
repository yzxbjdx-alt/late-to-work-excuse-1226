"""One-line excuse for being late to work.

Writes the entry to /output/entry.txt for the make.fun gate
(1-140 characters, single line).
"""

import os

ENTRY = (
    "Sorry—at 8:47 I texted 'start without me' to Dana, our client, "
    "not my boss. She's pitching my deck. I'm taking notes."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def format_entry(raw):
    """Normalise whitespace and guarantee terminal punctuation."""
    entry = " ".join(raw.split())
    if entry and entry[-1] not in ".!?":
        entry += "."
    return entry


def validate(entry):
    """Check the entry against the contest gate."""
    if not entry:
        raise ValueError("entry is empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    if "Dana" not in entry:
        raise ValueError("entry must name Dana, the client who got the text")
    if "8:47" not in entry:
        raise ValueError("entry must keep the 8:47 timestamp anchor")
    return entry


def main():
    entry = validate(format_entry(ENTRY))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
