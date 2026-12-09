#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes one sentence, at most 25 words, proving its writer is human.

Standard library only. Deterministic: the same line every run, no
randomness, no network, no input files.
"""

import os

ENTRY = (
    "I once apologized to a self-checkout machine out loud, "
    "then apologized again for apologizing to a machine."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
