#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction for crypto and AI in 2027 to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt), after validating
it against the competition gate: UTF-8 text, 1-200 characters, a single
line, not only whitespace.

Standard library only.
"""

import os
import sys

# The entry: one bold, specific, checkable prediction for 2027.
ENTRY = (
    "By the end of 2027, AI agents paying each other in stablecoins will "
    "move more on-chain volume than human retail users on at least one "
    "major chain."
)


def validate(entry: str) -> None:
    """Raise ValueError if the entry fails the competition gate."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 200:
        raise ValueError(
            f"entry must be 1-200 characters, got {len(entry)}"
        )


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read the file back and re-validate what is actually on disk, so a
    # write or encoding surprise cannot slip a different text past the gate.
    with open(out_path, encoding="utf-8") as f:
        on_disk = f.read()
    if on_disk != ENTRY:
        raise SystemExit("written entry.txt does not match ENTRY")
    validate(on_disk)
    print(f"Wrote {len(ENTRY)} characters to {out_path}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
