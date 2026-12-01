#!/usr/bin/env python3
"""One-line hotel review from a cat, for make.fun.

A cat checks into a hotel, rates the bed, the food and the staff,
and the punchline is where the cat was sleeping the whole time.
The script makes sure the review fits the contest gate, then puts
it in entry.txt exactly as checked, with nothing extra attached.
"""

import os
import sys

# The review itself, one line, 132 characters. Do not change the text.
REVIEW = "One star. The bed was warm, the food arrived late, and the staff woke me to ask if I was enjoying my stay. I was asleep on his face."

# Contest gate: entry.txt must be UTF-8, 1 to 159 characters, and
# must contain more than just whitespace.
LOWER = 1
UPPER = 159


def find_problem(line):
    """Return the first gate failure, or None when the line is fine."""
    if "\n" in line or "\r" in line:
        return "review must fit on a single line"
    if line.strip() == "":
        return "review cannot be empty or only spaces"
    if len(line) < LOWER or len(line) > UPPER:
        return "review is %d characters, the gate allows %d-%d" % (
            len(line),
            LOWER,
            UPPER,
        )
    return None


def publish(line):
    """Check the review, save it, and double-check what was saved."""
    trouble = find_problem(line)
    if trouble is not None:
        sys.stderr.write("cannot submit: %s\n" % trouble)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    with open(target, "r", encoding="utf-8") as handle:
        saved = handle.read()
    if saved != line:
        sys.stderr.write("cannot submit: entry.txt came back different\n")
        return 1
    print(line)
    print("characters: %d (gate %d-%d)" % (len(line), LOWER, UPPER))
    return 0


if __name__ == "__main__":
    sys.exit(publish(REVIEW))
