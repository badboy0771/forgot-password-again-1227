"""Forgot Your Password Again: The One-Line Excuse.

The excuse is not "too many passwords" -- everyone at a login screen
has that one ready. The real culprit is a specific person: 3 a.m. me,
mid banking-app reset spiral, inventing something clever that daylight
me was never briefed on. He has my email, he has my face for the
verification selfie, and he shares absolutely nothing else. So the
line defends the speaker by splitting them in two, names the exact
scene where the password was born, and lands on the stranger who
happens to hold the inbox the reset link goes to. One line, one
believable detail, and the faint shame of being locked out by
yourself again.
"""

import os
import sys

# Exactly one line, 119 characters: under the 140-character cap,
# no newline anywhere in the entry itself.
LINE = (
    "In my defense, 3 a.m. me set it during a banking-app reset "
    "spiral, and 3 a.m. me is basically a stranger with my email."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Gate-check the entry before it ever touches disk."""
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry is {len(line)} characters, cap is 140")
    encoded = line.encode("utf-8")  # raises if it is not valid UTF-8 text
    if encoded.decode("utf-8") != line:
        raise ValueError("entry does not round-trip as UTF-8")
    if line != line.strip():
        raise ValueError("entry must not carry padding whitespace")
    return line


def main():
    line = validate(LINE)
    folder = os.path.dirname(OUTPUT_PATH)
    os.makedirs(folder, exist_ok=True)
    # Write straight to the destination: the grader runs as another
    # user, so a private temp file would be unreadable to it.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
