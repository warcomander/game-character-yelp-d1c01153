"""One-line Yelp review from a Souls-like knight.

The knight narrates in first person: 47 deaths to the same cathedral
knight, who now nods at him like a regular. Two stars, accounted for
one at a time — the bonfire, and the player finally rolling left on
attempt 48, after the 40,000 souls were already gone.
"""

import os

ENTRY = (
    "★★☆☆☆ Died 47 times to the same cathedral knight; he nods at "
    "me now. One star for the bonfire, one for you finally rolling "
    "left — on attempt 48, after my 40,000 souls were gone."
)


def check_shape(line: str) -> None:
    """Reject anything that is not exactly one review line."""
    if not 1 <= len(line) <= 199 or "\n" in line:
        raise ValueError("entry must be one line of at most 199 characters")
    if not line.startswith("★★☆☆☆"):
        raise ValueError("review must open with its two-star rating")


def main() -> None:
    check_shape(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
