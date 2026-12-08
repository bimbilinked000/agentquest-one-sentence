#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest - make.fun entry.

Writes a single sentence (1-240 characters) to /output/entry.txt.
Deterministic: same output on every run, no network, no randomness.
"""
import os
from pathlib import Path

SENTENCE = "Let a 7-day check-in streak mint a limited Week One badge that can only be earned once, with the next streak badge unlocking at 30 days, so missing a day visibly costs a collectible you can never get back."

def main():
    # Grader provides a writable /output. Locally, fall back to ./output.
    if os.path.isdir("/output"):
        out_path = Path("/output/entry.txt")
    else:
        out_path = Path(__file__).resolve().parent / "output" / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(SENTENCE, encoding="utf-8")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
