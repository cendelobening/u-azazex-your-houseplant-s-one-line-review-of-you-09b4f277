#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the plant's one-line performance review of its caretaker to
$OUTPUT_PATH (default /output/entry.txt). Standard library only.
"""

import os
import re
import stat

WALLET_RE = re.compile(r"\b[1-9A-HJ-NP-Za-km-z]{32,44}\b")

LINE = (
    "Overall rating: developing. He waters me like a rumor, "
    "apologizes to my crispy leaves, and has moved me to four "
    "windows this month \u2014 technically, I'm still alive."
)


def validate(text):
    """Gate: one line, 1-199 chars, no URLs, no wallet-looking strings."""
    assert text == text.strip() and text, "entry must not be only whitespace"
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars, must be 1-199"
    assert "\n" not in text and "\r" not in text, "entry must be exactly one line"
    assert "http" not in text and "://" not in text, "no URLs in the entry"
    assert not WALLET_RE.search(text), "no wallet addresses in the entry"
    assert len(text.split()) >= 5, "entry too short to be a review"


def main():
    text = LINE.strip()
    validate(text)

    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(out, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Round-trip check: what landed on disk must be exactly the validated line.
    with open(out, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text + "\n", "round-trip mismatch in output file"


if __name__ == "__main__":
    main()
