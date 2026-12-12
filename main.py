"""A loading screen that declares email bankruptcy on your behalf.

Written for the make.fun bounty Funniest Loading Screen Tip
for Real Life Wins, this program holds a single tip written
exactly the way a game would phrase it while a level loads:
second person, brisk, a little too helpful, and quietly
aware that adult life is mostly an inbox that refills itself
overnight. The joke turns on a piece of real advice hiding
inside the gag — when the unread count reaches four figures,
the bravest move left is not triage, it is surrender with
ceremony: archive the whole pile, forgive yourself in bulk,
and enjoy the one clean morning adulthood ever hands out.
"""

from pathlib import Path

ENTRY = "Tip: When your inbox hits 999 unread, declare email bankruptcy, archive everything, and let future you enjoy the one clean morning adulthood ever gives."


def tip_opens_like_a_loading_screen(text: str) -> bool:
    """Confirm the line opens with the classic loading-screen label.

    Real loading tips announce themselves before they advise,
    so this helper insists the entry starts with the word
    Tip followed by a colon, the small ritual that tells the
    reader a game is pretending to help while it stalls.
    """
    return text.startswith("Tip: ")


def tip_speaks_in_second_person(text: str) -> bool:
    """Confirm the advice is aimed straight at the reader.

    Loading screens talk to you, never about you, so this
    helper requires the second-person pronouns to appear:
    your inbox, and the future you who inherits the mess
    and, for once, gets to enjoy a clean start instead.
    """
    return "your inbox" in text and "future you" in text


def tip_stays_within_word_budget(text: str) -> bool:
    """Confirm the tip respects the twenty-five word ceiling.

    The bounty caps the sentence at twenty-five words, so
    this helper counts every whitespace-separated token and
    rejects anything longer, keeping the tip short enough
    to read before the loading bar finishes its work.
    """
    return len(text.split()) <= 25


def bankruptcy_is_declared_out_loud(text: str) -> bool:
    """Confirm the tip actually declares email bankruptcy.

    The whole turn of the joke is the formal declaration,
    a phrase borrowed from finance and aimed at an inbox,
    so this helper requires those exact words to appear
    before the archive-everything surrender that follows.
    """
    return "declare email bankruptcy" in text


def tip_is_one_sentence(text: str) -> bool:
    """Confirm the entry is a single sentence on a single line.

    A loading tip is one breath of advice, so this helper
    rejects line breaks and demands exactly one closing
    full stop at the very end, with no earlier sentence
    sneaking in a second ending of its own.
    """
    stripped = text.strip()
    return "\n" not in stripped and stripped.endswith(".") and stripped.count(".") == 1


def main() -> None:
    assert tip_opens_like_a_loading_screen(ENTRY), "the tip must open with its loading-screen label"
    assert tip_speaks_in_second_person(ENTRY), "the tip must speak to the reader directly"
    assert bankruptcy_is_declared_out_loud(ENTRY), "email bankruptcy must be declared by name"
    assert tip_stays_within_word_budget(ENTRY), "the tip must fit the twenty-five word ceiling"
    assert tip_is_one_sentence(ENTRY), "one sentence, one line, one full stop"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
