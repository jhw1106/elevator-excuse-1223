#!/usr/bin/env python3
"""Between 7 and 8, Out of Reach.

Writes one plain-text line (160 characters or fewer) to
/output/entry.txt.
"""

import os

LINE = "I stopped between 7 and 8 — close enough to hear the man who mashes my close-door button panic, far enough that he can't reach it."


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
