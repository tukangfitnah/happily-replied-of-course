#!/usr/bin/env python3
"""Deliver the alarm clock's 5 A.M. text to the harness.

The clock is cheerful, a little smug, and has already committed its
owner to being awake in front of the one witness who matters.
"""

from pathlib import Path

TEXT = (
    "Good morning. Your mother texted 'up?' at 4:58, "
    "and I happily replied 'of course'."
)


def deliver() -> None:
    destination = Path("/output/entry.txt")
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(TEXT, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    deliver()
