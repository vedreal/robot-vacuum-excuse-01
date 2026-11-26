"""The robot vacuum's best excuse.

Entry for the make.fun bounty
u-golden-heron-44-the-robot-vacuum-s-best-excuse-53412214.

The excuse: the vacuum left one spot untouched because its map
marked the place "here be dragons" — and it is not paid to fight
dragons. The joke is rooted in the vacuum's own world (its map),
lands on a single read with a clean turn at the end, and sounds
like the small machine itself keeping a straight face.

The program writes the single excuse line to /output/entry.txt.
"""

import os

ENTRY = (
    "I left that spot untouched because my map marked it "
    "'here be dragons' and I am not paid to fight dragons."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
