#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins — entry writer.

Writes the chosen one-sentence error message to /output/entry.txt.
Deterministic, no network, stdlib only.
"""
import os

ENTRY = "Error 404: Destination not found — I followed my GPS for 30 minutes, arrived at my house, and it said 'you have reached your destination.'"

OUT = "/output/entry.txt"


def main():
    words = ENTRY.split()
    assert 1 <= len(words) <= 25, f"gate is at most 25 words, got {len(words)}"
    assert ENTRY.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    main()
