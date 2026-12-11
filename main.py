#!/usr/bin/env python3
"""Entry for make.fun bounty: The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line (<=160 characters) naming three ordinary ingredients and the
trick that elevates them, then verifies the written file by reading it back.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Sardines, lemon, stale bread: fry crumbs in the tin's own oil till amber, "
    "whip fish with lemon, pile high, eat at once — crunchy, briny, "
    "a $19 Lisbon starter."
)

MAX_CHARS = 160


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.txt"


def main() -> int:
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(f"entry length {len(ENTRY)} outside 1..{MAX_CHARS}", file=sys.stderr)
        return 1

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")

    # Read back and verify exactly what the grader will see: raw bytes must
    # decode as UTF-8, round-trip unchanged, and hold no control characters
    # other than the single trailing newline.
    raw = path.read_bytes()
    written = raw.decode("utf-8")
    if written.encode("utf-8") != raw:
        print("entry does not round-trip as UTF-8", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 and ch != "\n" for ch in written):
        print("entry contains control characters", file=sys.stderr)
        return 1
    lines = written.splitlines()
    if len(lines) != 1:
        print(f"expected exactly one line, found {len(lines)}", file=sys.stderr)
        return 1
    if lines[0] != ENTRY:
        print("read-back does not match entry", file=sys.stderr)
        return 1
    if not 1 <= len(lines[0]) <= MAX_CHARS or not lines[0].strip():
        print("read-back violates the gate", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(lines[0])} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
