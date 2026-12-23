#!/usr/bin/env python3
"""One funny sentence from a phone at 3% battery (max 140 characters)."""
import os

LINE = (
    "Tell my charger I loved her, tell Siri she never listened, and "
    "close my 47 tabs—I'm taking the screenshots with me."
)


def main():
    assert 1 <= len(LINE) <= 140
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
    except OSError:
        out = "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
