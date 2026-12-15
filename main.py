#!/usr/bin/env python3
"""Missed the 9 AM Call? Best One-Line Excuse Wins (draft)."""
import os
from pathlib import Path

LINE = 'Sorry — toothpaste in my eye at 8:58; I spent your call one-eyed at the sink, rinsing like a pirate with regrets.'
MAX_CHARS = 120


def validate(line: str) -> str:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) + 1 > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, max is {MAX_CHARS} incl. newline")
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
