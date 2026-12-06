#!/usr/bin/env python3
"""Last Commit Before the Long Weekend — make.fun entry.

Writes one line of text: the funniest git commit message an engineer
pushes right before logging off for a 3-day weekend.
SPDX-License-Identifier: MIT
"""

import os

ENTRY = "fix: it works on my machine, which is now off until Tuesday"

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"entry must be 1-280 characters, got {len(text)}")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {path}: {text!r} ({len(text)} chars)")


if __name__ == "__main__":
    main()
