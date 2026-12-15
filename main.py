#!/usr/bin/env python3
"""One-line excuse for missing the 9 a.m. call.

Believable, specific and self-inflicted: toothpaste in the eye two
minutes before the call, then a whole meeting spent one-eyed at
the sink. The pirate simile gives the apology its sting and its
forgiveness in the same breath, no alarm clocks or traffic harmed.
"""

import os

EXCUSE = (
    "Sorry — toothpaste in my eye at 8:58; I spent your call "
    "one-eyed at the sink, rinsing like a pirate with regrets."
)
LIMIT = 120  # gate: 1-120 chars, newline included


def deliver(message):
    """Validate the line, drop it in the output folder, echo it."""
    if "\n" in message or not message.strip():
        raise SystemExit("excuse must be one non-empty line")
    if len(message) > LIMIT:
        raise SystemExit(f"excuse runs {len(message)} chars, limit {LIMIT}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(message + "\n")
    print(message)


if __name__ == "__main__":
    deliver(EXCUSE)
