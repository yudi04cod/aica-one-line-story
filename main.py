#!/usr/bin/env python3
"""One Line, One Whole Story — writes a complete tiny story to /output/entry.txt."""

import os
import sys

# A whole arc in one line: forty years of keeping, one cut that turns
# private grief into other people's beginnings, and a final image —
# dancing in the leftover lace — that lands the change without explaining it.
STORY = (
    "Ruth kept her wedding dress forty years for the daughter she never had; "
    "at seventy she cut it into christening gowns for the neighbours' babies, "
    "and danced at every baptism wearing the leftover lace."
)


def main() -> int:
    story = STORY.strip()
    if "\n" in story or "\r" in story:
        raise ValueError("story must be a single line")
    if not 1 <= len(story) <= 240:
        raise ValueError(f"story must be 1-240 characters, got {len(story)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(story + "\n")
    print(f"{len(story)} chars: {story}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
