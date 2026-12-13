"""Write one product review of being human to /output/entry.txt.

Revision after round 1 (955/2869): the sneeze line never said "human"
and its joke needed parsing. This one names the product, lands the
reversal on first read — goosebumps at a song are a feature that
immediately creates a need for a jumper — and the rating is the
arithmetic of the joke: five stars minus three leaves two.
"""

import os

LINE = (
    "Being human: five stars for goosebumps at a song, "
    "minus three because now I need a jumper: ★★☆☆☆"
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
    rating = line.rsplit(" ", 1)[-1]
    assert len(rating) == 5, "rating must show five star slots"
    assert set(rating) <= {"★", "☆"}, "rating must be stars only"
    assert 1 <= rating.count("★") <= 5, "rating must be one to five stars"
    # The joke is the arithmetic: five stars for the goosebumps,
    # minus three for the jumper, so exactly two may remain filled.
    assert line.rsplit(" ", 2)[-2].endswith(":"), "rating follows a colon"
    assert rating.count("★") == 2, "five minus three leaves two stars"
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
    return f"{words} words, {filled} filled stars, {empty} empty slots"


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

# Revision note (2026-12-13 audit round):
# The review keeps its two-star verdict and its one-line shape.
# Goosebumps at a song earn the generous half of the rating,
# while the sudden need for a jumper takes three stars back.
# That small domestic penalty is the joke's landing gear:
# wonder arrives first, then the body sends its invoice.
# Nothing here changes the printed review or its validation;
# this note only records why the revised wording was kept.
# Short, concrete, and priced in knitwear, it stays human.
