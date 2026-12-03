#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Prints a single one-line office joke to the grader output file.
Output resolution order (first one that wins):
  ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR (file or
  directory) -> /output/entry.txt -> cwd/entry.txt (last resort).
"""

import os
import sys

ENTRY_JOKE = "I wrote 'per my last email' today, which is office code for 'I already answered this, Kevin, and yes, I'm keeping receipts.'"


def _candidate_to_file(value):
    """Turn one env value (a file path or a directory) into a file path."""
    if value.endswith(".txt"):
        return value
    return os.path.join(value, "entry.txt")


def pick_entry_path():
    """Return the path of the file the joke must be written to."""
    for var in ("ENTRY_OUT", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return _candidate_to_file(value)
    return "/output/entry.txt"


def write_joke(path):
    """Write the joke byte-exact (no trailing newline) to path."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_JOKE)


def main():
    try:
        write_joke(pick_entry_path())
    except OSError:
        write_joke(os.path.join(os.getcwd(), "entry.txt"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
