#!/usr/bin/env python3
"""The Moth's Yelp Review — entry program for The One-Line Laugh-Off.

Writes a single original funny line to ``entry.txt`` inside the output
directory named by the ``MAKEFUN_OUTPUT_DIR`` environment variable
(``/output`` on the grader). Standard library only, fully deterministic:
every run produces the identical line.
"""

import os
import sys

# The entry: one original line, written fresh for this competition.
# A moth eats wool, so from the moth's point of view the sweater is dinner —
# and a picky dinner guest leaves a review.
LINE = "The moth living in my wool sweater is drafting a stern Yelp review of my diet."

# The gate requires UTF-8 text of 1 to 200 characters, not only whitespace.
MAX_CHARS = 200


def main() -> int:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        print("entry line fails the 1-200 character gate", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Create the directory if needed, but never remove it: on the grader
    # it is a volume mount, and removing a mount point fails.
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    # Confirm what was written, so a bad write can never pass silently.
    with open(entry_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE + "\n":
        print("entry.txt content does not match the entry line", file=sys.stderr)
        return 1

    print("Wrote {} characters to {}".format(len(LINE), entry_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
