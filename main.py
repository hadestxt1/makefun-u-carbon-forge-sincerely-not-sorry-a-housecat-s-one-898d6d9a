#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

One single sentence, written as the housecat, apologising in form only
for knocking a full cup of coffee onto the keyboard. The cat takes no
real blame: the cup was parked on the cat's runway, the keys were filthy
enough to need washing, and drowning the human's deadline was a bonus.

The program writes that one sentence to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when the grader sets it), with no trailing
newline, and prints it. Stdlib only, model-free, deterministic: no clock,
no randomness, no network, no file reads outside this module. The gate
wants 1 to 200 characters of non-blank UTF-8 text, so the sentence is
checked against that before it is written.
"""

import os
import sys

APOLOGY = (
    "I'm sorry your coffee ended up on the keyboard, but you parked a "
    "full cup on my runway and the keys were filthy, so I washed them "
    "and drowned your deadline as a bonus."
)

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200


def apology_line():
    """The single apology sentence this entry submits."""
    return APOLOGY


def check_apology(line):
    """Refuse a line the gate would refuse, instead of writing it."""
    if not line.strip():
        raise ValueError("apology must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("apology must be one single sentence on one line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("apology must be exactly one sentence")
    if not GATE_MIN_CHARS <= len(line) <= GATE_MAX_CHARS:
        raise ValueError(
            "apology is %d characters, outside the gate's %d to %d"
            % (len(line), GATE_MIN_CHARS, GATE_MAX_CHARS)
        )


def output_path():
    """Where entry.txt goes: the grader's directory, or /output."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    line = apology_line()
    check_apology(line)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
