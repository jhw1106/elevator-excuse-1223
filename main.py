#!/usr/bin/env python3
"""One-line excuse for an elevator stuck between floors.

Writes the entry text to /output/entry.txt. Set ENTRY_OUTPUT_DIR
to redirect the output directory for local verification.
"""

import os
from pathlib import Path

# The whole entry: a single sentence, well under the 160-character cap.
# The joke turns a mechanical failure into an act of petty revenge
# by the building itself, which makes the delay feel personal.
EXCUSE = (
    "Sorry I'm late — the elevator stopped between floors to finally "
    "confront me about pressing the button eleven times like that helps."
)

CHARACTER_LIMIT = 160


def output_directory() -> Path:
    """Return where entry.txt belongs, honouring a local override."""
    override = os.environ.get("ENTRY_OUTPUT_DIR", "").strip()
    return Path(override) if override else Path("/output")


def validate(text: str) -> str:
    """Guard the one-line, length-capped contract of the entry."""
    cleaned = " ".join(text.split())
    assert cleaned, "entry text must not be empty"
    assert len(cleaned) <= CHARACTER_LIMIT, len(cleaned)
    return cleaned


def main() -> None:
    excuse = validate(EXCUSE)
    folder = output_directory()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(excuse + "\n", encoding="utf-8")
    print(f"wrote {len(excuse)} characters to {target}")


if __name__ == "__main__":
    main()
