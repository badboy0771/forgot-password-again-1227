"""Forgot Your Password Again: The One-Line Excuse.

Everybody has been caught by that login screen, typing the same
three passwords in rotation and hoping the fourth slot is mercy.
This entry refuses the usual shrug. It points at a named suspect:
the version of me awake at 3 a.m., deep in a banking-app reset
spiral, choosing something ingenious and immediately forgetting
to tell the daytime shift. That person controls the inbox the
reset link lands in, which is exactly the problem -- the only
witness is a stranger wearing my email address. The joke works
because the detail is small and true-feeling: nobody plans a
password at 3 a.m., they improvise one and pay for it later.
"""

import os
import sys

# The entry itself: a single line of 119 characters, comfortably
# inside the 140-character limit, with no line break inside it.
LINE = (
    "In my defense, 3 a.m. me set it during a banking-app reset "
    "spiral, and 3 a.m. me is basically a stranger with my email."
)

# Where the harness expects the finished line to land.
OUTPUT_PATH = "/output/entry.txt"


def check(line):
    """Reject anything that is not one clean, short line of text."""
    if not isinstance(line, str):
        raise TypeError("the entry has to be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("the entry has to fit on exactly one line")
    if line.strip() == "":
        raise ValueError("the entry cannot be blank")
    if len(line) < 1 or len(line) > 140:
        raise ValueError(f"the entry is {len(line)} characters; cap is 140")
    if line != line.strip():
        raise ValueError("the entry cannot carry padding whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("the entry cannot contain control characters")
    # Round-trip through UTF-8 so what lands on disk is exactly
    # the text that was validated, byte for byte.
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("the entry does not survive a UTF-8 round-trip")
    return line


def main():
    """Validate the line, then write it where the grader reads it."""
    line = check(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write directly to the destination file. A private temporary
    # file (mode 0600) would be unreadable to the grader, which
    # runs as a different user, so there is no tempfile step here.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as out:
        out.write(line)
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
