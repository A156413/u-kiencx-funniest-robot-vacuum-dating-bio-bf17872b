#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes one line, the funniest dating-app bio a robot vacuum cleaner
would write about itself, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: no network, no randomness, no clock.
"""

import os
import sys

BIO = (
    "I bump into furniture, eat cables, and get stuck under the couch "
    "\u2014 but I always come home to my dock. "
    "Swipe right, I'll map your place… and maybe your heart."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(BIO + "\n")
    print(BIO)
    return 0


if __name__ == "__main__":
    sys.exit(main())
