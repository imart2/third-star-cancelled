"""Write one product review of being human to /output/entry.txt.

Revision after round 6 (1326/5005): the grandmother excuse is the
first lie everyone reaches for, and stars posting flowers asks the
reader to picture a surreal errand before laughing. A polite lie
about a mother's fruitcake needs no decoding at all. Everyone has
praised a dish they dreaded, and everyone knows the praise cannot
be taken back once it becomes a Christmas tradition. The year
2009 prices the lie in repeated Decembers, not in adjectives.
Fruitcake is famously dense enough to bury things in, so the
three empty stars have a physical place to be: inside the next
one, which is already on its way whether the reviewer confesses
or keeps chewing. Two stars survive above the crust.
"""

import os

LINE = (
    "Being human: I lied about Mum's fruitcake in 2009, so every "
    "Christmas three stars get buried in another one: ★★☆☆☆"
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
    assert "I lied about Mum's fruitcake" in line, "the confession is polite"
    assert "in 2009" in line, "the year prices the repeated Christmases"
    assert "every Christmas" in line, "the ritual repeats, it does not end"
    rating = line.rsplit(" ", 1)[-1]
    assert len(rating) == 5, "rating must show five star slots"
    assert set(rating) <= {"★", "☆"}, "rating must be stars only"
    assert 1 <= rating.count("★") <= 5, "rating must be one to five stars"
    # The missing stars are not decoration: a fruitcake dense
    # enough to bury three of them explains exactly why only
    # two remain visible above the next Christmas loaf.
    assert "three stars get buried" in line, "stars vanish into the cake"
    assert "another one" in line, "the tradition repeats every Christmas"
    assert line.rsplit(" ", 2)[-2].endswith(":"), "rating follows a colon"
    assert rating.count("★") == 2, "three buried stars leave two visible"
    assert rating.count("☆") == 3, "the three buried stars stay empty"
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
    return f"{words} words, {filled} stars visible, {empty} buried"


def main() -> None:
    validate(LINE)
    # A quiet sanity echo: shape only, never the line itself, so logs
    # stay clean while a broken edit still shows up immediately.
    assert describe(LINE).startswith("20 words")
    # Three stars are inside the fruitcake, so the two filled
    # ones are survivors, not a compliment to the recipe.
    assert describe(LINE).endswith("3 buried")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

# Revision note (2026-12-14, after round 6):
# Round six barely moved, and that flatness is the lesson.
# A confession alone does not earn the laugh by itself.
# The grandmother excuse belongs to everybody already.
# Worse, the opening verb sounds like an actual killing.
# Readers spend their first breath decoding the lie.
# Flowers posted by stars then ask for surreal picturing.
# Nobody specific waits, suffers, or keeps acting afterwards.
# The punchline closes the account instead of opening one.
# A mother's fruitcake reverses every one of those faults.
# The polite lie is recognised before the sentence ends.
# Mum is one named relationship, not a generic employer.
# The year 2009 turns one compliment into many Decembers.
# Confessing now would wound her, so silence keeps baking.
# Next Christmas is already moving after the final word.
# Density gives the missing stars somewhere physical to go.
# Three empty slots match three stars buried in the loaf.
# Two filled stars read as survivors, not as praise.
# That is why the rating belongs inside the joke itself.
# Short, specific, and priced in fruitcake, it stays human.
# No villain, no speech, just chew and say thank you.
# The validator now also guards the yearly repetition itself,
# because a single fruitcake would only be an anecdote, while
# every Christmas since 2009 is the sentence being served.
