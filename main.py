#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the one-line review the houseplant would give its caretaker,
in the plant's own voice, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: the same line, byte for byte, on every run.
"""

import os

REVIEW = (
    "Two stars. You water me like a rumor, forget me like a password, "
    "then act personally betrayed when I start auditioning for the compost bin."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
