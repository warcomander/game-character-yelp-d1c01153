"""A game character files its one-star review, rebuilt after round 1.

The first entry replayed the stock Souls-like death count and scored
in the middle of the field. This rebuild switches the habit: a player
who hoards every potion for a harder boss, and a level-9 corpse that
ends up as the best-stocked shop in the valley.
"""

from pathlib import Path

REVIEW = (
    "★☆☆☆☆ I died at level 9 carrying 99 healing potions and a "
    "resurrection feather he was saving for a harder boss; my corpse "
    "is now the best-stocked shop in the valley."
)
LIMIT = 199
TARGET = Path("/output/entry.txt")


def check(review: str) -> str:
    """Mirror the gate: one line, inside the limit, rating first."""
    if not review.startswith("★☆☆☆☆ "):
        raise ValueError("a one-star review opens with its rating")
    if "\n" in review or review != review.strip() or "  " in review:
        raise ValueError("the review must stay on one clean line")
    if review.count("★") != 1 or review.count("☆") != 4:
        raise ValueError("exactly one star was earned, no more")
    if not 1 <= len(review) <= LIMIT:
        raise ValueError("the review is outside the character limit")
    return review


def publish() -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(check(REVIEW) + "\n", encoding="utf-8")


if __name__ == "__main__":
    publish()
