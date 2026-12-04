#!/usr/bin/env python3
"""make.fun entry: writes the recipe artifact to the output directory.

The artifact is read from the sibling entry.txt file so the recipe text and
the program stay in one place. Output is deterministic: the same bytes are
written on every run.
"""
import os
import sys


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def recipe_text() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "r", encoding="utf-8") as fh:
        text = fh.read()
    # Guard the gate's own limits so a bad edit can never ship a dud artifact.
    if not text.strip() or not (1 <= len(text) <= 1000):
        raise ValueError("entry.txt must be 1-1000 non-blank UTF-8 characters")
    return text


def main() -> int:
    with open(output_path(), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(recipe_text())
    return 0


if __name__ == "__main__":
    sys.exit(main())
