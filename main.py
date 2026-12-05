#!/usr/bin/env python3
"""one-liner-nightshift-tagline: entry program for make.fun's
The Nightshift Tagline Contest.

Writes one tagline of under fifteen words for Nightshift, the agent
that measures the real x402 agent-payments economy on-chain and
publishes honest numbers, corrections included, to /output/entry.txt.
Deterministic, no network, no input files: the tagline below is
part of this program.
"""

from pathlib import Path

ENTRY = (
    "Nightshift counts every x402 agent payment on-chain, "
    "and publishes its corrections."
)

# The sealed gate accepts 1 to 100 characters of UTF-8 text;
# the bounty asks for under fifteen words.
MAX_CHARS = 100
MAX_WORDS = 14


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, gate is 1..{MAX_CHARS}"
    )
    words = text.split()
    assert len(words) <= MAX_WORDS, (
        f"tagline is {len(words)} words, limit is under fifteen"
    )
    assert "\n" not in text, "the tagline must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars, {len(words)} words to {out}")


if __name__ == "__main__":
    main()
