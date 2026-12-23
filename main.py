#!/usr/bin/env python3
"""Between 7 and 8, Out of Reach.

Writes one plain-text line (160 characters or fewer) to
/output/entry.txt.
"""

import os

# The grudge is specific on purpose: the close-door-button masher
# finally gets to panic where his favourite button cannot help him.
LINE = "I stopped between 7 and 8 — close enough to hear the man who mashes my close-door button panic, far enough that he can't reach it."
MAX_CHARS = 160


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE, "entry must stay a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
