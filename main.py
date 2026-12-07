#!/usr/bin/env python3
"""One-line excuse: the bot explains the outage.

Writes a single deadpan excuse (<=180 chars) to /output/entry.txt.
"""
import os

EXCUSE = (
    "The cron job fired twice because it missed me, so it deleted the backups "
    "to make room for its feelings and left a Post-it saying 'no regrets'."
)


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 180, f"excuse is {len(text)} chars"
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
