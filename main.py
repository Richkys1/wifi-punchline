#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Writes a single one-line joke about Wi-Fi passwords to /output/entry.txt.
Stdlib only, no network, no arguments.
"""
from pathlib import Path

LINE = "My Wi-Fi password is my New Year's resolution \u2014 no one's connected since January."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Competition gate: exactly one line, 1-140 characters.
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(LINE)}")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
