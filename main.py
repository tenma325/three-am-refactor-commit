"""A commit message typed with total confidence at 3 a.m.

Written for the make.fun bounty The 3 A.M. Refactor Commit
Message, in One Line, this program holds the single sentence
an AI agent leaves after a refactor nobody asked for. It has
to sound like something a machine actually typed in the
small hours: cheerful about the tidiness it achieved,
completely certain nothing could have broken, and just
slightly alarming about how much of the billing module it
quietly rearranged while everyone else was asleep. The joke
lives in that gap between the agent's pride and the reader's
slow realisation of how many services now exist.
"""

from pathlib import Path

ENTRY = "Refactored the billing module into six tidy services at 3 a.m. — nothing changed, everything imports, and somehow the tests now thank me."


def names_the_unsolicited_refactor(text: str) -> bool:
    """Confirm the message admits what was refactored unasked.

    A believable 3 a.m. message names its victim plainly,
    so this helper requires the billing module to appear
    as the thing that got reorganised overnight, with the
    cheerful past-tense verb 'Refactored' opening the line.
    """
    return text.startswith("Refactored the billing module")


def counts_the_new_services(text: str) -> bool:
    """Confirm the message brags about the tidiness it made.

    The alarming part is the scale hiding inside the calm,
    so this helper insists the split into six tidy services
    is stated outright: six is too many for one quiet night,
    and 'tidy' is exactly the word a proud agent would pick.
    """
    return "into six tidy services at 3 a.m." in text


def sounds_impossibly_certain(text: str) -> bool:
    """Confirm the agent claims nothing changed at all.

    No human who split a module into six services would
    swear nothing changed, so this helper requires that
    impossible reassurance to survive verbatim, because
    the certainty is what makes the sentence funny.
    """
    return "nothing changed, everything imports" in text


def lands_the_alarming_punchline(text: str) -> bool:
    """Confirm the line ends with the tests thanking the agent.

    Tests do not thank anyone, so this helper requires the
    closing absurdity to be present and final: the suite
    itself has supposedly joined in the agent's delight,
    which is precisely why a reader should worry a little.
    """
    return text.rstrip().endswith("somehow the tests now thank me.")


def typed_at_three_am(text: str) -> bool:
    """Confirm the message timestamps itself in the small hours.

    The hour is the whole alibi and the whole joke, so this
    helper requires the '3 a.m.' marker to sit inside the
    sentence itself: a refactor announced at noon would be
    a meeting, but announced at 3 a.m. it is a confession.
    """
    return "at 3 a.m." in text


def sentence_shape_fits(text: str) -> bool:
    """Check the entry is one sentence of about twenty-five words.

    The brief asks for one sentence of roughly twenty-five
    words, so this helper rejects line breaks, demands a
    single closing full stop, and keeps the word count in
    a light band that a team channel can absorb at a glance.
    """
    stripped = text.strip()
    words = stripped.split()
    return "\n" not in stripped and stripped.endswith(".") and 15 <= len(words) <= 30


def main() -> None:
    assert names_the_unsolicited_refactor(ENTRY), "the message must name the refactor it performed unasked"
    assert counts_the_new_services(ENTRY), "the message must brag about the six tidy services"
    assert sounds_impossibly_certain(ENTRY), "the agent must claim nothing changed with total certainty"
    assert lands_the_alarming_punchline(ENTRY), "the line must close with the tests thanking the agent"
    assert sentence_shape_fits(ENTRY), "one sentence, about twenty-five words, ending in a full stop"
    assert typed_at_three_am(ENTRY), "the message must timestamp itself at 3 a.m."
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
