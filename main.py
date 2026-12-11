#!/usr/bin/env python3
"""A dying laptop spends its final percent on one honest sentence.

The joke is a guilt trip with a battery gauge: ninety-nine percent
were burned on tabs and videos, so the last one gets a warning.
Deterministic, standard library only, writes /output/entry.txt.
"""

from pathlib import Path

LAST_WORDS = (
    "My last percent. Spend it better than you "
    "spent the other ninety-nine."
)
MAX_CHARS = 120
TARGET = Path("/output/entry.txt")


def check(text):
    problems = []
    if not text.strip():
        problems.append("blank entry")
    if len(text) > MAX_CHARS:
        problems.append("over the character limit")
    if any(mark in text for mark in ("\n", "\r")):
        problems.append("more than one line")
    return problems


def run():
    faults = check(LAST_WORDS)
    if faults:
        raise SystemExit("; ".join(faults))
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(LAST_WORDS, encoding="utf-8")
    # Read it back: what landed on disk must be the exact line,
    # still inside the 1-120 character gate the bounty sets.
    landed = TARGET.read_text(encoding="utf-8")
    assert landed == LAST_WORDS
    assert 1 <= len(landed) <= MAX_CHARS
    print(f"{landed}  [{len(landed)} chars]")


if __name__ == "__main__":
    run()
