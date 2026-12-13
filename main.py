"""One-line entry: writes the line to /output/entry.txt."""

import os

ENTRY = '★☆☆☆☆ I died at level 9 carrying 99 healing potions and a resurrection feather he was saving for a harder boss; my corpse is now the best-stocked shop in the valley.'
CAP = 199


def main() -> None:
    if not 1 <= len(ENTRY) <= CAP or "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be one non-blank line within the cap")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
