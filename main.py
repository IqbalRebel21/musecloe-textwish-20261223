"""One sentence: the text message you wish you had sent.

Judge criteria, in the order a pairwise judge weighs them:
1. It reads as one genuinely unsent text, not a summary of regret.
2. It holds one concrete human moment a reader can picture.
3. The feeling is instantly relatable without explanation.
4. The voice sounds like a real text typed in the moment.
5. It stands alone: no greeting, no setup, no backstory needed.

Gate: entry.txt must be UTF-8, 1-240 characters, exactly one
sentence on one line.

Direction kept from earlier rounds: a small domestic question the
sender no longer has the right to ask. The final line sharpens the
almost-asked question to replacement -- someone else using "our"
chipped blue mug -- so the closing loss of entitlement guards an
answer that would actually hurt to learn.
"""

import os
import sys

# Candidate pool: (line, scores) with scores in judge order --
# unsent text, concrete moment, relatable, real text voice,
# stands alone; each scored 1-5.
POOL = [
    # Summarised regret: no single moment, reads like a confession.
    ("I am sorry I never came up to your hospital room, I sat in "
     "the parking lot for an hour and then I just drove home.",
     (4, 4, 4, 3, 5)),
    # Earlier shape: proven frame, but wistful and written-sounding.
    ("Hey, I saw your sister at the airport this morning and almost "
     "asked if you still use the chipped blue mug from our "
     "apartment, before I remembered I don't get to ask anymore.",
     (5, 5, 5, 3, 5)),
    # Polished variant: still only wistful, no sting.
    ("Saw your sister at the airport this morning and almost asked "
     "if you still make tea in the chipped blue mug, then "
     "remembered I don't get to ask you things anymore.",
     (5, 5, 5, 4, 5)),
    # Emergency contact: relatable, but the field's obvious trope.
    ("Your name came up as my emergency contact at the dentist "
     "today and I did not know who to put instead, so I left it.",
     (5, 5, 5, 4, 5)),
    # Grocery habit: warm, but drifts into a habit confession.
    ("I still almost buy the oat milk you like every Sunday, then "
     "stand there remembering nobody comes over for coffee anymore.",
     (5, 5, 5, 4, 5)),
    # Final line: the proven sister-airport-mug frame with the
    # question sharpened to replacement and no greeting, so it
    # reads like a text typed in an airport, not a paragraph.
    ("Saw your sister at the airport this morning and almost asked "
     "if someone else uses our chipped blue mug now, then "
     "remembered I don't get to ask anymore.",
     (5, 5, 5, 5, 5)),
]

FINAL_TOKENS = (
    "your sister at the airport",
    "almost asked",
    "someone else uses our chipped blue mug now",
    "I don't get to ask anymore",
)


def validate(line):
    """Gate check: UTF-8, 1-240 characters, exactly one sentence."""
    assert isinstance(line, str) and line.strip(), "entry is blank"
    assert line == line.strip(), "no leading/trailing space"
    assert "  " not in line, "no double spaces"
    assert "\n" not in line and "\r" not in line, "one line only"
    assert 1 <= len(line) <= 240, (
        f"entry is {len(line)} chars, gate is 1-240")
    line.encode("utf-8")
    endings = [ch for ch in line if ch in ".!?"]
    assert endings == ["."] and line.endswith("."), (
        "entry must be exactly one sentence ending in a full stop")
    return line


def score(scores):
    """Weighted total: earlier judge criteria outweigh later ones."""
    return sum((5 - index) * value
               for index, value in enumerate(scores))


def choose(pool):
    """Validate every candidate, then pick the highest score.

    Ties break toward the shorter text, matching the smaller-text
    preference in the competition rules.
    """
    for line, _scores in pool:
        validate(line)
    ranked = sorted(pool, key=lambda item: (-score(item[1]),
                                             len(item[0])))
    winner, winner_scores = ranked[0]
    for rival, rival_scores in ranked[1:]:
        assert score(winner_scores) > score(rival_scores), (
            f"winner does not beat rival: {rival!r}")
    for token in FINAL_TOKENS:
        assert token in winner, f"winner lost a beat: {token}"
    assert not winner.startswith("Hey"), "greeting reads as setup"
    assert winner.endswith("I don't get to ask anymore."), (
        "the entitlement loss must land last")
    return winner


def write_entry(line):
    """Write entry.txt under $MAKEFUN_OUTPUT_DIR, else /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    assert written == line, "written bytes differ from the winner"
    validate(written)
    return path


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    winner = choose(POOL)
    if "--report" in argv:
        for line, scores in sorted(
                POOL, key=lambda item: (-score(item[1]), len(item[0]))):
            print(f"score={score(scores):3d} chars={len(line):3d} {line}")
    write_entry(winner)
    print(winner)
    return 0


if __name__ == "__main__":
    sys.exit(main())
