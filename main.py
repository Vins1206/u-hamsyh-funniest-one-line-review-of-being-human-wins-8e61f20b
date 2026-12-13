"""Write one product review of being human to /output/entry.txt.

Drafted candidates, each a single sentence of at most 25 words closing
with a star rating:

1. Moon landing versus repeatedly biting the same cheek.
2. Rent, groceries, and apologising to knees for stairs.
3. No return policy, a leaking nose, and bubble-wrap knees.
4. Paid dental cleaning while sharks replace teeth free.
5. Daily charging, weekly groceries, and crashing after awkward talk.
6. A premium brain that makes breathing and blinking manual.

The last candidate is the most distinctive: the joke happens in the
reader's own body as they read it, rather than merely describing a
familiar inconvenience.
"""

import os


CANDIDATES = (
    "Being human: we landed on the Moon, but I still bite the same cheek twice a week \u2014 \u2605\u2605\u2606\u2606\u2606",
    "Human experience: mostly paying rent, buying groceries, and apologizing to my knees for stairs \u2014 \u2605\u2605\u2606\u2606\u2606",
    "Human body: no return policy, nose leaks, knees pop like bubble wrap on stairs \u2014 \u2605\u2605\u2606\u2606\u2606",
    "Human design flaw: teeth need professional cleaning twice a year, yet sharks replace theirs free forever \u2014 \u2605\u2606\u2606\u2606\u2606",
    "Being human needs daily charging, weekly groceries, and still crashes after one awkward conversation \u2014 \u2605\u2605\u2606\u2606\u2606",
    "Being human: premium brain, but now I'm manually breathing, blinking, and wondering where my tongue rests \u2014 \u2605\u2605\u2606\u2606\u2606",
)

REVIEW = CANDIDATES[-1]


def validate(text):
    """Check the gate and the brief before anything is written."""
    if not 1 <= len(text) <= 180:
        raise ValueError("entry must be 1 to 180 characters")
    if len(text.replace("\u2014", " ").split()) > 25:
        raise ValueError("review must be 25 words or fewer")
    if any(mark in text for mark in ".!?"):
        raise ValueError("review must be a single sentence")
    rating = text.rsplit(" ", 1)[-1]
    if len(rating) != 5 or set(rating) - {"\u2605", "\u2606"}:
        raise ValueError("review must close with a five-star rating scale")
    stars = rating.count("\u2605")
    if not 1 <= stars <= 5:
        raise ValueError("rating must be one to five stars")
    if rating != "\u2605" * stars + "\u2606" * (5 - stars):
        raise ValueError("filled stars must come before empty stars")


def main():
    # Every draft must satisfy the brief, not only the chosen review,
    # so a future edit cannot quietly promote an invalid candidate.
    for candidate in CANDIDATES:
        validate(candidate)
    try:
        os.makedirs("/output", exist_ok=True)
        destination = "/output/entry.txt"
        with open(destination, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(REVIEW)
    except OSError:
        destination = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "entry.txt"
        )
        with open(destination, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    main()
