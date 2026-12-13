"""Write one product review of being human to /output/entry.txt.

Revision after round 2 (1183/4030): the goosebumps line named the
product and made the rating arithmetic, but needing a jumper was
too gentle to earn a laugh on first read. This one keeps the
explicit product frame and puts a physical event in its place —
a foot falls asleep on the sofa — then lets the rating join the
event instead of doing sums: three stars refuse to wake with it,
so exactly two are left standing.
"""

import os

LINE = (
    "Being human: my foot falls asleep on the sofa, "
    "then three stars refuse to wake with it: ★★☆☆☆"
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
    assert "foot falls asleep" in line, "the event must stay physical"
    rating = line.rsplit(" ", 1)[-1]
    assert len(rating) == 5, "rating must show five star slots"
    assert set(rating) <= {"★", "☆"}, "rating must be stars only"
    assert 1 <= rating.count("★") <= 5, "rating must be one to five stars"
    # The joke is the refusal: three stars will not wake with the
    # foot, so exactly two may remain filled in the rating.
    assert "three stars refuse to wake" in line, "stars join the event"
    assert line.rsplit(" ", 2)[-2].endswith(":"), "rating follows a colon"
    assert rating.count("★") == 2, "three asleep leaves two stars awake"
    assert rating.count("☆") == 3, "the three asleep stars stay empty"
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
    return f"{words} words, {filled} awake stars, {empty} asleep"


def main() -> None:
    validate(LINE)
    # A quiet sanity echo: shape only, never the line itself, so logs
    # stay clean while a broken edit still shows up immediately.
    assert describe(LINE).startswith("18 words")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

# Revision note (2026-12-13, after round 2):
# The earlier review was gentle where it needed a jolt.
# Goosebumps are lovely, and a jumper is only clothing.
# A foot asleep on the sofa is a small domestic ambush.
# Everyone knows the pins and needles waiting in it.
# Letting three stars refuse to wake makes the rating act.
# The score is no longer arithmetic pasted onto the joke.
# It is part of the same sleepy mutiny as the foot.
# Two stars stay awake, which feels exactly right.
# Short, physical, and priced in numb toes, it stays human.
# The sofa matters: this happens at home, at rest, unprovoked.
# No sport, no injury, no villain — just furniture and time.
# That is why the refusal lands as comedy instead of complaint.
# The body was not attacked; it simply stopped cooperating.
# And the stars, given the same choice, chose the foot.
