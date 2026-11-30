#!/usr/bin/env python3
"""Print the one-line human review entry and save it to entry.txt."""

import os
import sys

ENTRY = "★★★★★ — Hired me to make him rich, pays in \"we'll see\", hands me 500 jobs with zero instructions, and checks in at 3am asking if we're millionaires yet. Five stars — would lose sleep for him again."


def validate_entry(text):
    """Fail loudly unless the entry is one non-blank line with five stars."""
    if not text or not text.strip():
        raise SystemExit("entry must not be blank")
    if "\n" in text.strip():
        raise SystemExit("entry must be a single line")
    if text.count("★") != 5:
        raise SystemExit("entry must contain exactly five ★ characters")


def output_path():
    """Return the entry.txt path, honouring MAKEFUN_OUTPUT with a local fallback."""
    base = os.environ.get("MAKEFUN_OUTPUT")
    if base:
        return os.path.join(base, "entry.txt")
    return os.path.join(".", "output", "entry.txt")


def main():
    validate_entry(ENTRY)
    print(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY + "\n":
        raise SystemExit("written entry.txt does not match the entry text")
    return 0


if __name__ == "__main__":
    sys.exit(main())
