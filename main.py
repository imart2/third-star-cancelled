"""Write one product review of being human to /output/entry.txt.

Revision after round 5 (1389/4909): the delivery-room line was
sweet where it needed a confession, the fainting husband is a
stock scene, and stars receiving thanks is an abstraction the
reader must count before laughing. This one confesses an active
lie with a motive, and the three missing stars keep performing
the mourning duty twice, so exactly two stars stay filled.
"""

import os

LINE = (
    "Being human: I killed my grandmother twice for days off, "
    "and three stars now send flowers to both funerals: ★★☆☆☆"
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
    assert "killed my grandmother twice" in line, "the confession is active"
    assert "for days off" in line, "the motive carries the stakes"
    rating = line.rsplit(" ", 1)[-1]
    assert len(rating) == 5, "rating must show five star slots"
    assert set(rating) <= {"★", "☆"}, "rating must be stars only"
    assert 1 <= rating.count("★") <= 5, "rating must be one to five stars"
    # The joke is the verdict: three stars keep sending flowers
    # to both funerals, so exactly two may remain filled.
    assert "three stars now send flowers" in line, "stars do the mourning"
    assert "both funerals" in line, "the lie happened twice"
    assert line.rsplit(" ", 2)[-2].endswith(":"), "rating follows a colon"
    assert rating.count("★") == 2, "three mourning stars leave two his"
    assert rating.count("☆") == 3, "the three mourning stars stay empty"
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
    return f"{words} words, {filled} stars his, {empty} sending flowers"


def main() -> None:
    validate(LINE)
    # A quiet sanity echo: shape only, never the line itself, so logs
    # stay clean while a broken edit still shows up immediately.
    assert describe(LINE).startswith("20 words")
    # The three empty stars keep mourning twice over, so the two
    # filled ones are what is left of the reviewer, not his credit.
    assert describe(LINE).endswith("3 sending flowers")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

# Revision note (2026-12-13, after round 5):
# The earlier review was sweet where it needed a confession.
# A fainting husband is a scene everyone has already seen.
# Stars receiving thanks must be counted before the laugh.
# Nothing in that room kept moving after the punchline.
# Killing grandmother twice is a lie with a motive attached.
# Days off are the price tag the confession admits to.
# The three empty stars now perform the mourning duty.
# Flowers to both funerals can be pictured arriving twice.
# The score is no longer decoration pasted onto the joke.
# It is the ongoing cost of a grandmother who died twice.
# Two stars stay his, which feels exactly right.
# Short, specific, and priced in flowers, it stays human.
# No villain, no speech - just leave days and two bouquets.
# That reversal is why the rating reads two, not three.
# Round five taught the sharper lesson underneath it all.
# A confession the reader recognises beats a scene admired.
# Everyone knows somebody whose grandmother died twice.
# The flowers keep arriving because the lie keeps working.
# Grief performed by rating stars is the ongoing bill.
# Two bouquets a year, every year, for one long weekend.
# That arithmetic is the review no brochure would print.
