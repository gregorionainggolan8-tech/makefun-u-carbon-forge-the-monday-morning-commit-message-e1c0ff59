#!/usr/bin/env python3
"""The Monday Morning Commit Message — make.fun program/v1 entry.

Writes one original one-sentence git commit message to /output/entry.txt,
explaining why production broke on Monday morning.
Pure standard library: no network, no model calls, no input.
The line is fixed in this file, so every run is byte-identical.
"""

import os

TARGET = "/output/entry.txt"
LIMIT = 200

# The commit message: a Friday "typo fix" that "corrected" prod's hostname
# to localhost — a fix that broke everything, told in one sentence.
# Tightened: no relative clause, the reversal lands in one glance.
LINE = "fix: Monday's outage was Friday's 'typo fix' correcting the production database hostname to localhost"


def build_line() -> str:
    """Return the fixed commit message, validated against the gate."""
    line = LINE
    if not line.strip():
        raise ValueError("commit message must not be only whitespace")
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"commit message is {len(line)} chars, must be 1-{LIMIT}")
    if line.count(".") > 1 or line.rstrip().endswith("."):
        raise ValueError("commit message must be exactly one sentence")
    return line


def emit(line: str) -> None:
    """Write exactly the commit message to TARGET, with no trailing newline."""
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


def main() -> None:
    emit(build_line())


if __name__ == "__main__":
    main()
