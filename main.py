#!/usr/bin/env python3
"""Grandma's Funniest One-Liner entry.

Writes the single line to /output/entry.txt after checking it against
the bounty's rules: one line only, at most 120 characters, no padding.
The file is read back afterwards so a silent write failure cannot
produce a wrong entry.
"""

import os
import sys

LIMIT = 120
DESTINATION = "/output/entry.txt"

# "Collateral" — 99 of 120 characters. The joke escalates from a
# sewing-kit discovery to a hostage negotiation, and the sign-off
# lands the twist in the final two words.
ENTRY = (
    "Found 11 of your baby teeth in my sewing kit. "
    "Keeping them as collateral until you visit. - Grandma"
)


def problems(text):
    """Return a list of rule violations in text (empty means valid)."""
    found = []
    if not text.strip():
        found.append("entry is empty")
    if "\n" in text or "\r" in text:
        found.append("entry spans more than one line")
    if text != text.strip():
        found.append("entry has leading or trailing whitespace")
    if len(text) > LIMIT:
        found.append(f"entry is {len(text)} chars, limit is {LIMIT}")
    return found


def main():
    issues = problems(ENTRY)
    if issues:
        for issue in issues:
            print(f"error: {issue}", file=sys.stderr)
        return 1

    folder = os.path.dirname(DESTINATION)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)

    with open(DESTINATION, encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            print("error: file on disk differs from the entry", file=sys.stderr)
            return 1

    # Report the headroom so a future edit that creeps over the
    # limit is obvious in the run log.
    print(f"wrote {len(ENTRY)}/{LIMIT} characters to {DESTINATION}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
