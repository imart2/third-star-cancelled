"""Write one product review of being human to /output/entry.txt.

Revision after round 4 (1482/4683): the blush line named the
product and let the stars plead guilty, but nobody specific
was hurt, the table was a generic witness, and the legal
label closed the joke instead of opening a consequence.
This one keeps the explicit product frame and raises the
stakes: the reviewer faints at his wife's delivery, wakes
with a juice box, and she still thanks three stars before
him, so exactly two stars stay filled for the supporter.
"""

import os

LINE = (
    "Being human: I fainted at my wife's delivery, woke with a "
    "juice box, and she still thanks three stars before me: ★★☆☆☆"
)


def validate(line: str) -> str:
    """Hold the line to the gate and the brief.

    Gate: UTF-8 text of 1-180 characters, not only white space.
    Brief: a single sentence of 25 words or fewer that closes
    with a star rating of one to five stars.
    """
    assert 1 <= len(line) <= 180, "entry must be 1-180 characters"
    assert "\n" not in line, "entry must be exactly one line"
    assert line.strip(), "entry must not be only white space"
    assert line == line.strip(), "entry must not pad the line with spaces"
    assert len(line.split()) <= 25, "review must be 25 words or fewer"
    assert line.count(".") == 0, "review must be a single sentence"
    assert line.startswith("Being human:"), "review must name the product"
    assert "fainted at my wife's delivery" in line, "the moment is unrepeatable"
    assert "juice box" in line, "the juice box carries the scene"
    rating = line.rsplit(" ", 1)[-1]
    assert len(rating) == 5, "rating must show five star slots"
    assert set(rating) <= {"★", "☆"}, "rating must be stars only"
    assert 1 <= rating.count("★") <= 5, "rating must be one to five stars"
    # The joke is the verdict: she thanks three stars before
    # him, so exactly two may remain filled in the rating.
    assert "thanks three stars before me" in line, "stars steal the credit"
    assert line.rsplit(" ", 2)[-2].endswith(":"), "rating follows a colon"
    assert rating.count("★") == 2, "three thanked first leaves two stars his"
    assert rating.count("☆") == 3, "the three thanked stars stay empty"
    return line


def describe(line: str) -> str:
    """Summarise a checked line for a human reading the terminal.

    The summary never reaches the output file; it exists so a person
    running this by hand can see the shape of the verdict at a glance
    without opening anything.
    """
    filled = line.count("★")
    empty = line.count("☆")
    words = len(line.split())
    return f"{words} words, {filled} stars his, {empty} thanked first"


def main() -> None:
    validate(LINE)
    # A quiet sanity echo: shape only, never the line itself, so logs
    # stay clean while a broken edit still shows up immediately.
    assert describe(LINE).startswith("22 words")
    # The wife thanks the empty stars first, so the two filled
    # ones are the reviewer's consolation, never his credit.
    assert describe(LINE).endswith("3 thanked first")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

# Revision note (2026-12-13, after round 4):
# The earlier review was clever where it needed stakes.
# A blush at an accusation of nothing harms nobody named.
# The whole table was a witness without a relationship.
# Pleading guilty closed the joke as an abstract label.
# Nothing in that room kept moving after the punchline.
# A delivery room cannot be replayed for a second take.
# The supporter becomes the patient nobody planned for.
# Waking with a juice box makes the fainting photographable.
# His wife did the work while he received the sugar.
# She still thanks three stars before him, every time.
# That "still" keeps the consequence moving after the scene.
# The three empty stars steal credit that should be his.
# The score is no longer decoration pasted onto the joke.
# It is his wife's ongoing verdict on his support.
# Two stars stay his, which feels exactly right.
# Short, specific, and priced in gratitude, it stays human.
# No villain, no speech — just blood, timing, and juice.
# That reversal is why the rating reads two, not three.
