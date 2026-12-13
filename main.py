"""Write one product review of being human to /output/entry.txt.

Revision after round 7 (1158/5075): the fruitcake lie improved the
rank but its punchline was a surreal object, and Mum never acted.
One wrong word to a wife needs no decoding at all. Everyone knows
calling her 'Mum' mid-argument cannot be unsaid, and everyone knows
she will collect on it daily. She and the three missing stars now
call the reviewer 'young man' at home, so the punishment is still
running after the last word. Two stars survive the marriage.
"""

import os

LINE = (
    "Being human: I called my wife 'Mum' mid-argument, so she "
    "and three stars now call me 'young man' at home: ★★☆☆☆"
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
    assert "called my wife 'Mum'" in line, "one wrong word starts it"
    assert "mid-argument" in line, "the timing makes it unforgivable"
    assert "she and three stars" in line, "the wife collects with help"
    rating = line.rsplit(" ", 1)[-1]
    assert len(rating) == 5, "rating must show five star slots"
    assert set(rating) <= {"★", "☆"}, "rating must be stars only"
    assert 1 <= rating.count("★") <= 5, "rating must be one to five stars"
    # The missing stars are not decoration: they joined the wife's
    # side, which is exactly why only two remain on the reviewer's.
    assert "call me 'young man'" in line, "the punishment is a nickname"
    assert "at home" in line, "the sentence is served domestically"
    assert line.rsplit(" ", 2)[-2].endswith(":"), "rating follows a colon"
    assert rating.count("★") == 2, "three stars defected, two remain"
    assert rating.count("☆") == 3, "the defected stars stay empty"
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
    return f"{words} words, {filled} stars loyal, {empty} defected"


def main() -> None:
    validate(LINE)
    # A quiet sanity echo: shape only, never the line itself, so logs
    # stay clean while a broken edit still shows up immediately.
    assert describe(LINE).startswith("21 words")
    # Three stars defected to the wife, so the two filled ones are
    # the loyal remainder, not a compliment to the product.
    assert describe(LINE).endswith("3 defected")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

# Revision note (2026-12-14, after round 7):
# Round seven improved, and that improvement is the lesson.
# A polite lie with a yearly ritual does earn its laugh.
# But buried stars ask the reader to picture a surreal cake.
# Mum herself never acts, so the stakes stay politely low.
# The next Christmas is only another loaf arriving on time.
# Nobody in the sentence collects on the confession daily.
# A wife called 'Mum' needs no decoding from anyone alive.
# The horror lands in one word, before the rating even arrives.
# She retaliates with a nickname that fits the crime exactly.
# Three stars defect to her side and help enforce the sentence.
# 'Young man' at home is a punishment still running tonight.
# Two stars stay loyal, which feels generous under the regime.
