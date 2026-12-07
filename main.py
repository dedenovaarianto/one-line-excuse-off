#!/usr/bin/env python3
"""Entry program for the make.fun "The One-Line Excuse-Off" bounty.

Writes one excuse for breaking production (one line, at most 180
characters, no trailing newline) to /output/entry.txt. Standard
library only, fully deterministic: no network, no randomness, no
timestamps, no environment input.
"""

import os

ENTRY = (
    "The feature flag promised 10% rollout, but the config service "
    "rounded it up to everyone, including the payment page, and "
    "the rollout is now complete."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
