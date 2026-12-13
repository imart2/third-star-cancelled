"""Write one product review of being human to /output/entry.txt.

Revision after round 3 (1034/4407): the foot-asleep line named
the product and let the stars join the event, but nobody else
was in the room and nothing kept moving after the punchline.
This one keeps the explicit product frame and adds witnesses:
a blush at an accusation of nothing convinces the whole table,
and the rating itself pleads guilty, so exactly two stars are
left innocent enough to stay filled.
"""

import os

LINE = (
    "Being human: I blush when accused of nothing, so the whole "
    "table believes it and three stars plead guilty: ★★☆☆☆"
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
    assert "accused of nothing" in line, "the accused must be innocent"
    rating = line.rsplit(" ", 1)[-1]
    assert len(rating) == 5, "rating must show five star slots"
    assert set(rating) <= {"★", "☆"}, "rating must be stars only"
    assert 1 <= rating.count("★") <= 5, "rating must be one to five stars"
    # The joke is the verdict: three stars plead guilty with the
    # blush, so exactly two may remain filled in the rating.
    assert "three stars plead guilty" in line, "stars join the verdict"
    assert line.rsplit(" ", 2)[-2].endswith(":"), "rating follows a colon"
    assert rating.count("★") == 2, "three guilty leaves two stars innocent"
    assert rating.count("☆") == 3, "the three guilty stars stay empty"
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
    return f"{words} words, {filled} innocent stars, {empty} guilty"


def main() -> None:
    validate(LINE)
    # A quiet sanity echo: shape only, never the line itself, so logs
    # stay clean while a broken edit still shows up immediately.
    assert describe(LINE).startswith("20 words")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

# Revision note (2026-12-13, after round 3):
# The earlier review was cosy where it needed witnesses.
# A foot asleep on the sofa harms nobody but its owner.
# Nothing in that room kept moving after the punchline.
# A blush is a signal the body sends without permission.
# Accused of nothing, the face still files a confession.
# The whole table reads that confession and believes it.
# Innocence loses to circulation, which is the human part.
# Letting three stars plead guilty makes the rating testify.
# The score is no longer decoration pasted onto the joke.
# It is part of the same false verdict as the blush.
# Two stars stay innocent, which feels exactly right.
# Short, social, and priced in embarrassment, it stays human.
# The table matters: this happens in company, under eyes.
# No crime, no villain, no evidence — just blood and timing.
# That is why the plea lands as comedy instead of complaint.
# The body was not guilty; it simply stopped cooperating.
# And the stars, given the same choice, chose the table.
# That choice is why the rating reads two, not three.
