#!/usr/bin/env python3
"""Pitch a Game in One Line — make.fun entry.

Writes a single game pitch line (1-140 UTF-8 characters) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The pitch: a roguelike where every death erases a skill, and the
final boss is everything you forgot — one line, 105 characters.
"""

import os

PITCH = (
    "FORGET-ME-NOT: a roguelike where every death erases a skill, "
    "and the final boss is everything you forgot."
)

# Bounty gate: entry must be 1-140 UTF-8 characters, no trailing newline.
assert 1 <= len(PITCH.encode("utf-8")) <= 140, "pitch must be 1-140 chars"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)
    print(PITCH)


if __name__ == "__main__":
    main()
