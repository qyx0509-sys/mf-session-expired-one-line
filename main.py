#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (165 characters, no trailing newline)
to /output/entry.txt. Deterministic, no network, no randomness.
"""
import os

LINE = "Your session expired. Please log in again: your unsaved work left without a note, took your afternoon, and your password \u2014 the one you just used \u2014 is suddenly wrong."

def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
