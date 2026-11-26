#!/usr/bin/env python3
"""Roast the Smart Fridge: One Line, Best Laugh Wins — make.fun bounty entry.

Writes one roast line about the smart fridge to /output/entry.txt: the fridge
snitches on its owner to the doctor after 14 empty opens. Fresh angle, sting at the end.

Usage:
    python3 main.py [--output-dir DIR] [--check] [--print]

--check validates the line (1-160 chars, single line, no edge whitespace)
without writing anything. --print also echoes the line to stdout.
"""

import argparse
import os
import sys

ENTRY = "My smart fridge just sent me a push notification: 'You opened me 14 times today and ate nothing. I'm telling your doctor.'"


def validate_entry(text: str) -> str:
    """Check the roast against the bounty gates and return it unchanged."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry is {len(text)} chars, must be 1-160")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    return text


def write_entry(text: str, out_dir: str) -> str:
    """Write the validated line to entry.txt inside out_dir; return its path.

    The write is atomic: the line goes to a temp file in the same directory
    first, then replaces entry.txt, so a crash can never leave a half-written
    entry behind.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp_path, path)
    return path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write the smart-fridge roast line.")
    parser.add_argument(
        "--output-dir",
        default=os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
        help="directory for entry.txt (default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    parser.add_argument("--check", action="store_true", help="validate only, write nothing")
    parser.add_argument("--print", action="store_true", help="also print the line")
    args = parser.parse_args(argv)

    text = validate_entry(ENTRY)
    if args.check:
        print(f"entry OK: {len(text)} chars, single line")
        return 0
    path = write_entry(text, args.output_dir)
    if args.print:
        print(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
