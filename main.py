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

# Bounty gate: one sentence, at most 25 words, 1-250 characters.
MAX_WORDS = 25
MAX_CHARS = 250
TERMINATORS = ".!?"


def validate(entry: str) -> None:
    """Fail loudly if the entry ever violates the bounty gate."""
    terminal = sum(1 for ch in entry if ch in TERMINATORS)
    if terminal != 1:
        raise SystemExit(
            f"ENTRY must be exactly one sentence "
            f"(found {terminal} terminal punctuation marks)"
        )
    words = entry.split()
    if len(words) > MAX_WORDS:
        raise SystemExit(
            f"ENTRY must be at most {MAX_WORDS} words "
            f"(found {len(words)})"
        )
    if not 1 <= len(entry) <= MAX_CHARS:
        raise SystemExit(
            f"ENTRY must be 1-{MAX_CHARS} characters "
            f"(found {len(entry)})"
        )


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
