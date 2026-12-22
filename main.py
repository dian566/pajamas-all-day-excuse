#!/usr/bin/env python3
# The Funniest One-Line Excuse for Wearing Pajamas All Day
# Writes the single entry line to /output/entry.txt exactly as-is.
# SPDX-License-Identifier: MIT

from pathlib import Path

TEXT = (
    "I wore real pants for eleven minutes, felt my soul quietly leave "
    "my body, and changed back into pajamas — this is a medical "
    "decision now, please respect it."
)


def validate(text):
    # Gate: exactly one line, 1-200 characters, not only whitespace.
    if not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    return text


def run():
    text = validate(TEXT)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    run()
