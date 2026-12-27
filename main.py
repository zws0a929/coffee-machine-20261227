#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Coffee Machine Gave for Being Slow on Monday.

Writes one line (<=160 characters) to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output). Standard library only.
"""

LINE = (
    "Sorry, I'm not slow - my beans clocked in hungover, my water is "
    "buffering, and on Mondays I identify as a French press."
)

import os
import stat
import sys


def validate(line):
    """Ensure the entry is a single line within the bounty limits."""
    if not isinstance(line, str):
        raise ValueError("LINE must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("LINE must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"LINE must be 1-160 characters, got {len(line)}")
    lowered = line.lower()
    if "http" in lowered or "@" in line:
        raise ValueError("LINE must not contain links or mentions")
    return line


def write_output(line):
    """Write entry.txt into MAKEFUN_OUTPUT_DIR (default /output)."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, (line + "\n").encode("utf-8"))
    finally:
        os.close(fd)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return path


def main():
    line = validate(LINE)
    path = write_output(line)
    print(f"Wrote {path} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
