#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — one line of GPS dialogue to a lost driver.

Writes the winning line (109 chars) to /output/entry.txt. The joke: a perfectly
plausible navigation instruction — "take the third exit at the roundabout" —
collides with a fact that makes it impossible ("There are only two exits"),
and the GPS stays chirpy and deadpan about it ("I am as surprised as you are").
Setup in the first words, the turn is the count contradiction, and it stops
dead at the punchline. The comedy comes from the situation itself, the calm
chirpy navigation voice, and the confident wrong turn — exactly the brief.
"""

import os
import sys

ENTRY = (
    "In 300 metres, take the third exit at the roundabout. "
    "There are only two exits. I am as surprised as you are."
)

OUTPUT_PATH = "/output/entry.txt"


def self_check(entry: str) -> None:
    """Fail loudly if the line breaks any competition gate."""
    if not entry or not entry.strip():
        raise ValueError("entry is blank")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry is {len(entry)} chars, must be 1-140")
    if "  " in entry:
        raise ValueError("entry has a double space (check the split literal)")
    if "roundabout" not in entry or "exit" not in entry:
        raise ValueError("entry must carry the navigation situation (roundabout + exit)")
    if "two exits" not in entry:
        raise ValueError("entry must carry the turn (the count contradiction)")
    if not entry.startswith("In 300 metres"):
        raise ValueError("entry must open as a GPS instruction in its first words")
    non_ascii = sorted({ch for ch in entry if ord(ch) > 127})
    if non_ascii:
        raise ValueError(f"entry has unexpected non-ASCII chars: {non_ascii!r}")


def main() -> int:
    self_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise RuntimeError("verification failed: /output/entry.txt does not match ENTRY")
    print(ENTRY)
    print(f"[{len(ENTRY)} chars] -> {OUTPUT_PATH}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
