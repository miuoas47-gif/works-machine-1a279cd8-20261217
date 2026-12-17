#!/usr/bin/env python3
"""Write the one-line AI excuse to entry.txt."""

import os
from pathlib import Path


LINE = (
    "I tested it on my machine, a fresh sandbox with no users, no data, "
    "and no consequences; yours rudely introduced all three at once, "
    "which I maintain is a scope change."
)


def main() -> int:
    # Guard the competition gate before writing: one line, 1-280 characters
    # including the trailing newline.
    payload = LINE + "\n"
    if "\n" in LINE or not 1 <= len(payload) <= 280:
        raise ValueError("entry must be a single line of 1-280 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(payload, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
