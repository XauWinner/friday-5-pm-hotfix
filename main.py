#!/usr/bin/env python3
"""Friday 5 PM Hotfix — one-line entry writer.

Emits the sealed hotfix line to ``entry.txt`` inside the output
directory. The line is checked before anything is written, so an
invalid entry can never leave behind a partial file.
"""

import os
import sys

HOTFIX_LINE = "fix: revert 5pm deploy, checkout 500s gone"
MAX_CHARS = 100
DEFAULT_OUTPUT_DIR = "/output"


def find_problem(line: str) -> str | None:
    """Return a human-readable problem, or None when the line is fine."""
    if line.strip() == "":
        return "entry is empty"
    if len(line) > MAX_CHARS:
        return "entry is longer than 100 characters"
    if "\n" in line or "\r" in line:
        return "entry spans more than one line"
    return None


def written_correctly(path: str, expected: str) -> bool:
    """Re-read the file and confirm it holds exactly the expected bytes."""
    with open(path, "rb") as stream:
        return stream.read() == expected.encode("utf-8")


def main() -> int:
    problem = find_problem(HOTFIX_LINE)
    if problem is not None:
        print(f"refusing to write entry: {problem}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="") as stream:
        stream.write(HOTFIX_LINE)
    if not written_correctly(destination, HOTFIX_LINE):
        print("verification failed: entry.txt does not match", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
