#!/usr/bin/env python3
"""Friday 5 PM Hotfix — writes one sharp commit line for a Friday 5 PM hotfix.

Deterministic: the line is a fixed constant, so every run writes byte-identical
output. The sealed gate requires /output/entry.txt to be UTF-8 text of 1 to 100
characters, not only white space. `validate` enforces exactly that before
anything is written; a line that fails the gate exits non-zero and writes
nothing.
"""

import os
import sys

ENTRY = "fix: revert 5pm deploy, checkout 500s gone"

MAX_CHARS = 100


def validate(line: str) -> None:
    """Reject any line that would fail the sealed gate."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} cap"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"gate rejected entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
