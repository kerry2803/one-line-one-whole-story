#!/usr/bin/env python3
"""One Line, One Whole Story - make.fun bounty entry.

Writes one complete tiny story (a character, a turn, an ending) to
/output/entry.txt. Deterministic: the same line, byte-identical, on
every run. No network, no input files, stdlib only.
"""

import os

STORY = (
    "Mara counted the till at midnight, slipped one warm coin into her shoe, "
    "and walked out of the bakery she'd owned for forty years without "
    "looking back."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)
    # Read-back verification (revision after v1 check): the sealed gate
    # needs 1-240 UTF-8 chars, not whitespace-only. Fail loudly here
    # rather than shipping a truncated file.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == STORY, "entry.txt does not match the story"
    assert 1 <= len(written) <= 240, "entry length outside 1-240 chars"
    assert written.strip(), "entry is whitespace-only"


if __name__ == "__main__":
    main()
