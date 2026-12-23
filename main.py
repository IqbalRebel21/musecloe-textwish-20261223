#!/usr/bin/env python3
"""One sentence: the text message you wish you had sent.

The entry is chosen, not merely asserted.  A pool of candidate texts is
drafted from several emotional angles (a visit never made, a call never
returned, a goodbye never said), each candidate is scored against the
judging criteria for this kind of one-liner, and the winner must pass a
strict one-sentence validator before it is printed.

Judging criteria this program optimises for:
  * specificity   - a concrete place, object or span of time beats an
                    abstract declaration of feeling;
  * the turn      - the sentence should pivot: intention, then failure,
                    so the regret lands in the final clause;
  * restraint     - no melodrama, no cliche, no explaining the emotion
                    the reader can already feel;
  * text voice    - it must read like something actually typed into a
                    phone, lowercase and unpolished, not like a poem;
  * one sentence  - a single sentence of at most 240 characters, so the
                    whole confession has to fit in one breath.
"""

# ---------------------------------------------------------------------------
# Candidate drafts, grouped by the angle they come from.  Keeping the angles
# separate matters: ten drafts of the same hospital scene would only prove
# that scene is strong, while drafts from different regrets force the
# scoring below to compare genuinely different kinds of loss.
# ---------------------------------------------------------------------------

DRAFTS = {
    # The visit that never happened: physically close, emotionally absent.
    "visit_never_made": [
        "i'm sorry i never came up to your hospital room, i sat in the "
        "parking lot for an hour practicing what to say, then i just "
        "drove home.",
        "i was in the hospital cafeteria when they called your name and "
        "i still told myself i'd go up after one more coffee.",
        "your room was 214 and i got as far as the elevator twice "
        "before i went back down to my car.",
    ],
    # The call or message left unanswered until it was too late.
    "call_never_returned": [
        "i saw your name on my phone that night and thought i'd call "
        "you back in the morning like there would always be a morning.",
        "your last voicemail is still saved and i have never once been "
        "able to press play on it.",
        "i typed out three replies to your last text and deleted every "
        "one because none of them sounded right enough.",
    ],
    # The ordinary goodbye that turned out to be the last one.
    "goodbye_never_said": [
        "i keep thinking about how i just waved from the driveway "
        "instead of getting out of the car to hug you properly.",
        "if i had known that was the last sunday i would not have "
        "spent it looking at my phone at your kitchen table.",
        "you asked me to stay for tea and i said i was in a hurry and "
        "i have been in a hurry about nothing ever since.",
    ],
    # The thing that was true but never said while it could still help.
    "truth_never_told": [
        "you were not a burden and i hate that i let you go on "
        "apologising for needing help like you had to earn it.",
        "i was proud of you the whole time and i do not know why i "
        "acted like saying it out loud would cost me something.",
        "it was never your fault that i stayed away, i was just scared "
        "and it was easier to let you think i was busy.",
    ],
    # A different angle entirely: grief carried by an ordinary object.
    # These drafts test whether a thing left behind can beat a scene --
    # the coat still hanging up says "they are not coming back" without
    # anyone having to say the word death.
    "object_left_behind": [
        "your coat is still on the hook by the door and i keep "
        "reaching past it like moving it would make it final.",
        "i finally washed your mug last week and stood there crying "
        "over a clean cup like an idiot.",
        "your shoes are where you left them and nobody in this house "
        "has the heart to be the one who moves them.",
    ],
    # Another angle: the apology owed downward, to a child, or upward,
    # to a parent -- where the power imbalance is the whole wound.
    "apology_across_generations": [
        "i am sorry i made you the adult in our house when you were "
        "nine and i was supposed to be the one holding it together.",
        "dad, i understand now why you were tired all the time and i "
        "wish i had told you before i learned it the same way.",
        "you did your best with what you had and i spent years "
        "punishing you for not having more.",
    ],
    # And the smallest angle of all: no death, no hospital, just a
    # friendship allowed to lapse one unanswered week at a time.
    "friendship_left_to_lapse": [
        "i miss us and i know i am the one who stopped replying first "
        "so i do not get to act surprised that we drifted.",
        "happy birthday three years late, i thought about you every "
        "single year and talked myself out of it every single year.",
    ],
}

MAX_CHARS = 240


def all_candidates():
    """Flatten the angle groups into (angle, text) pairs."""
    return [(angle, text) for angle, texts in DRAFTS.items() for text in texts]


# ---------------------------------------------------------------------------
# Scoring.  Each criterion is a small, inspectable rule so the choice of
# winner can be explained rather than trusted.  Scores are deliberately
# crude: they exist to surface the strongest draft, and the final ranking
# is printed in full so a human can disagree with it.
# ---------------------------------------------------------------------------

CONCRETE_MARKERS = (
    "parking lot", "hospital", "cafeteria", "elevator", "driveway",
    "kitchen table", "voicemail", "phone", "car", "room", "hour",
    "morning", "sunday", "tea", "coffee",
)

TURN_MARKERS = ("then", "still", "instead", "but", "never", "just")

# Phrases a judge has read a thousand times.  A draft that reaches for
# one of these is borrowing someone else's grief instead of reporting
# its own, so each hit costs more than a concrete detail earns.
CLICHE_MARKERS = (
    "miss you so much", "gone too soon", "in a better place",
    "watching over", "forever in my heart", "words cannot",
    "no words", "broken heart", "meant the world", "always be with",
)

# Abstract nouns name the emotion instead of staging the scene that
# causes it; the strongest one-liners let the reader supply these.
ABSTRACT_MARKERS = (
    "grief", "regret", "sorrow", "pain", "loss", "guilt", "shame",
    "closure", "healing", "journey",
)

# Self-incrimination: the sender convicts themselves in plain words
# ("i never", "i just", "i sat") rather than blaming circumstance.
CONFESSION_MARKERS = (
    "i never", "i just", "i sat", "i stopped", "i deleted",
    "i talked myself out", "i let you", "i made you", "i spent",
)


def score(text):
    """Return (total, breakdown) for one candidate sentence."""
    lowered = text.lower()
    breakdown = {}

    # Specificity: concrete places, objects and spans of time.  A named
    # duration ("for an hour") is worth extra: it proves the sender was
    # really there, close enough to have acted, for a measurable while.
    breakdown["specificity"] = 2 * sum(
        1 for marker in CONCRETE_MARKERS if marker in lowered
    )
    if "for an hour" in lowered or "three years" in lowered:
        breakdown["specificity"] += 3

    # The turn: a pivot word signals intention collapsing into failure.
    breakdown["turn"] = 2 * sum(
        1 for marker in TURN_MARKERS if f" {marker} " in f" {lowered} "
    )

    # Confession: direct apology plus self-incriminating verbs.  This
    # is what separates "i'm sorry i never came up" from a tasteful
    # observation about loss -- the sender is the villain of the text.
    breakdown["confession"] = (
        (3 if "sorry" in lowered else 0)
        + 2 * sum(1 for marker in CONFESSION_MARKERS if marker in lowered)
    )

    # Rhythm: comma-separated clauses that shorten toward the end mimic
    # a confession losing its nerve; a short final clause ("then i just
    # drove home") lands harder than one that explains itself.
    clauses = [part.strip() for part in text.rstrip(".!?").split(",")]
    breakdown["rhythm"] = 0
    if len(clauses) >= 3:
        breakdown["rhythm"] += 2
    if clauses and len(clauses[-1].split()) <= 6:
        breakdown["rhythm"] += 3

    # Text voice: lowercase, first person, addressed to "you".  An
    # exclamation mark breaks the voice -- nobody types one into this
    # text -- so it is penalised rather than merely unrewarded.
    breakdown["text_voice"] = (
        (2 if text == lowered else 0)
        + (2 if lowered.startswith("i") or " i " in lowered else 0)
        + (2 if " you" in lowered or " your" in lowered else 0)
        - (4 if "!" in text else 0)
    )

    # Restraint: shorter is usually braver, but a sentence needs enough
    # room for the scene; reward the middle band, not the extremes.
    length = len(text)
    breakdown["restraint"] = 4 if 90 <= length <= 170 else 2 if length <= MAX_CHARS else 0

    # Penalties: cliches and abstract emotion-words, counted openly in
    # the breakdown so a losing draft shows exactly why it lost.
    breakdown["cliche_penalty"] = -5 * sum(
        1 for marker in CLICHE_MARKERS if marker in lowered
    )
    breakdown["abstract_penalty"] = -2 * sum(
        1 for marker in ABSTRACT_MARKERS
        if f" {marker} " in f" {lowered} " or f" {marker}." in lowered
    )

    return sum(breakdown.values()), breakdown


def rank(candidates):
    """Score every candidate and return them best-first."""
    scored = []
    for angle, text in candidates:
        total, breakdown = score(text)
        scored.append((total, angle, text, breakdown))
    # Ties break toward the shorter sentence: saying less, later, hurts more.
    scored.sort(key=lambda item: (-item[0], len(item[2])))
    return scored


# ---------------------------------------------------------------------------
# Validation.  The winner is only printed if it is provably one sentence
# within the character limit; a draft that fails here can never win, no
# matter how it scored.
# ---------------------------------------------------------------------------

ABBREVIATIONS = ("mr.", "mrs.", "ms.", "dr.", "e.g.", "i.e.", "etc.")


def validate(text):
    """Raise ValueError unless text is one sentence of <= MAX_CHARS.

    "One sentence" is checked strictly, because every loophole here is
    one a judge would spot instantly: an ellipsis smuggling in a pause
    that is really a second thought, an abbreviation whose full stop
    fakes a sentence boundary, quotation marks turning the text into
    reported speech, or a URL doing the talking instead of the sender.
    """
    if not isinstance(text, str) or not text or text != text.strip():
        raise ValueError("empty or padded text")
    if "\n" in text or "\t" in text:
        raise ValueError("text message must be a single line")
    if "  " in text:
        raise ValueError("double space suggests two texts glued together")
    if len(text) > MAX_CHARS:
        raise ValueError(f"{len(text)} characters exceeds {MAX_CHARS}")
    if len(text.split()) < 5:
        raise ValueError("too short to carry a scene, a turn and a confession")
    if text[0] in "\"'“”" or text[-1] in "\"'“”":
        raise ValueError("no quotation marks: this is the text itself")
    if "http" in text or "www." in text:
        raise ValueError("no links: the sentence must do its own work")
    if "..." in text or "…" in text:
        raise ValueError("ellipsis is a second sentence in disguise")
    lowered = text.lower()
    if any(abbr in lowered for abbr in ABBREVIATIONS):
        raise ValueError("abbreviation full stop fakes a sentence boundary")
    if text[-1] not in ".!?":
        raise ValueError("sentence must end with terminal punctuation")
    if text[-2] in ".!?":
        raise ValueError("doubled terminal punctuation")
    inner = text[:-1]
    if any(mark in inner for mark in ".!?"):
        raise ValueError("more than one sentence")
    # Exactly one terminal mark in the whole text, at the very end.
    if sum(text.count(mark) for mark in ".!?") != 1:
        raise ValueError("exactly one terminal punctuation mark allowed")
    return True


def self_test_validator():
    """Prove the validator rejects the cheats it claims to reject."""
    invalid = [
        "i am sorry. i should have come up to see you that night.",
        "i sat in the parking lot for an hour... then i drove home.",
        "dr. patel said you were stable so i went home and slept.",
        "x" * (MAX_CHARS + 1) + ".",
        "i never came up to your room that night",
        "i never came up!!",
        "see https://example.com for what i could not say to you.",
    ]
    for bad in invalid:
        try:
            validate(bad)
        except ValueError:
            continue
        raise AssertionError(f"validator wrongly accepted: {bad!r}")
    # And the apostrophes in a real text voice must survive validation.
    assert validate("i'm sorry i never came up to your room that night.")
    return len(invalid)


def main():
    rejected = self_test_validator()
    candidates = [(angle, text) for angle, text in all_candidates()
                  if validate(text)]
    # Every angle must field at least two drafts, otherwise the pool is
    # rigged toward whichever regret happened to get the most attempts.
    for angle, texts in DRAFTS.items():
        if len(texts) < 2:
            raise AssertionError(f"angle {angle} fields fewer than 2 drafts")
    ranked = rank(candidates)
    best_score, best_angle, winner, breakdown = ranked[0]
    runner_score, runner_angle, runner_up, _ = ranked[1]
    validate(winner)

    print(winner)
    print(f"{len(winner)} characters, 1 sentence")
    print(f"angle: {best_angle}, score: {best_score}, {breakdown}")
    print(f"chosen from {len(ranked)} drafts across {len(DRAFTS)} angles; "
          f"validator self-test rejected {rejected} invalid forms")
    print(f"runner-up ({runner_angle}, score {runner_score}, "
          f"margin {best_score - runner_score}): {runner_up}")


if __name__ == "__main__":
    main()
