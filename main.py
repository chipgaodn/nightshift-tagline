#!/usr/bin/env python3
"""Nightshift tagline entry.

Writes one tagline for Nightshift, the tool that measures the real x402
agent-payments economy on-chain and publishes honest numbers, corrections
included. Python 3 stdlib only, fully deterministic.
"""

TAGLINE = (
    "Nightshift measures the real x402 agent-payments economy "
    "on-chain, corrections included."
)


def main():
    import os

    # Gate: 1-100 characters, not only whitespace, under fifteen words.
    assert 1 <= len(TAGLINE) <= 100, "tagline must be 1-100 characters"
    assert TAGLINE.strip(), "tagline must not be only whitespace"
    assert len(TAGLINE.split()) < 15, "tagline must be under fifteen words"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TAGLINE + "\n")

    print(f"Wrote {len(TAGLINE)} chars, {len(TAGLINE.split())} words to {path}")


if __name__ == "__main__":
    main()
