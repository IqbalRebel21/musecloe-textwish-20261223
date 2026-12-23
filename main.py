#!/usr/bin/env python3
"""One Sentence: The Text Message You Wish You Had Sent.

Method (from the published judge brief, criteria in order):
1. The entry must BE the unsent text, not a note about wishing.
2. It must carry a concrete human moment (person / thing / place / time).
3. It must stay instantly relatable to a stranger.
4. It must read like a real typed text, not written prose.
5. It must stand alone: no explanation, no setup, no second sentence.

A pool of drafts across different angles (parent, ex, friend, guilt,
gratitude, drift) is scored on those five criteria, then run through a
pairwise round-robin the way the judge pairs entries. The first three
obvious ideas (generic miss-you / sorry / love-you) are deliberately
absent: hundreds of entrants write those, so originality starts later.
The winning shape is a small concrete detail that opens a bigger story
and a quiet final beat that lands last.
"""

import os
import re

# (draft, is_the_text, concrete_moment, relatable, real_text_voice, stands_alone)
# Scores 0-5 per judge criterion, in the brief's order of importance.
POOL = [
    # Guilt: a specific place, a specific hour, a confession as the last beat.
    ("i'm sorry i never came up to your hospital room, i sat in the parking lot for an hour practicing what to say, then i just drove home.",
     5, 5, 5, 5, 5),
    # Gratitude learned late: an inherited habit instead of a grand statement.
    ("hey dad, i check the locks twice every night now just like you did, and i wish i'd thanked you instead of rolling my eyes.",
     5, 5, 5, 5, 4),
    # A parent understood only after becoming one.
    ("hey mom, i can't sleep now until i hear my daughter's key in the door, and i finally get why you always waited up for me.",
     5, 5, 4, 5, 4),
    # The unsaid thing at a goodbye.
    ("i wish i'd told you at the airport that i wasn't mad, i was just trying not to cry in front of everyone.",
     5, 4, 5, 5, 4),
    # An object kept plugged in as a hope.
    ("you left your charger at my place in june and i still leave it plugged in by the couch in case you come back for it.",
     5, 5, 4, 4, 4),
    # A small lie that was really care.
    ("hey mom, i lied when i said i'd already eaten, i just didn't want you to get up and cook for me again.",
     5, 4, 5, 5, 3),
    # News with nowhere to go after a drift.
    ("hey, i got the job, and you're still the first person i wanted to call before i remembered we don't do that anymore.",
     5, 3, 5, 5, 4),
    # A form that asks who matters most.
    ("i saw your name on my emergency contact form today and couldn't bring myself to replace it with anyone else's.",
     5, 5, 4, 3, 4),
    # An apology for laughing at the wrong moment.
    ("i'm sorry i laughed when you cried in the car that night, i didn't know how to say i was scared too.",
     5, 4, 4, 5, 4),
    # Care offered at a doorstep, kept small on purpose.
    ("i'm outside your building with the soup you like, can i just leave it at the door and not make this weird?",
     5, 5, 3, 5, 3),
    # A number that outlived its owner.
    ("happy birthday dad, i kept your number saved under 'dad' even though a stranger answers it now.",
     5, 4, 4, 4, 4),
    # A house, a porch, a sound.
    ("please don't sell grandma's house yet, i never got to sit on the porch one last time and hear the screen door slam.",
     5, 5, 3, 4, 4),
    # A voicemail kept for the quiet hours.
    ("i still have the voicemail where you just say call me back, and i play it when the house gets too quiet.",
     5, 4, 4, 4, 3),
    # A child who looks like someone.
    ("your kid waved at me at the grocery store today and i almost cried because she has your exact smile.",
     5, 4, 3, 4, 3),
]

# Judge criteria are ordered: earlier ones outweigh later ones.
WEIGHTS = (16, 8, 4, 2, 1)

CLICHE = ("i miss you", "i love you", "forever", "always in my heart",
          "meant to be", "soulmate", "never forget you")


def validate(text):
    """Gate: UTF-8 text of 1-240 chars; brief: exactly one sentence."""
    if not (1 <= len(text) <= 240):
        return False
    if not text.strip():
        return False
    # One sentence: a single terminal mark, only at the very end.
    body = text.rstrip()
    terminals = [m.start() for m in re.finditer(r"[.!?]", body)]
    if len(terminals) != 1 or terminals[0] != len(body) - 1:
        return False
    if "\n" in text:
        return False
    # It must be the text itself, not a note about the wish.
    lowered = text.lower()
    if "i wish i had sent" in lowered or "this text" in lowered:
        return False
    return True


def score(candidate):
    text, *criteria = candidate
    total = sum(w * c for w, c in zip(WEIGHTS, criteria))
    # Small penalties the brief implies: cliche phrasing, prose length.
    lowered = text.lower()
    total -= 6 * sum(1 for phrase in CLICHE if phrase in lowered)
    if len(text) > 170:
        total -= 3
    if not validate(text):
        total -= 1000
    return total


def pairwise_winner(pool):
    """Round-robin: every draft faces every other, higher score takes
    the pair; ties go to the shorter text, mirroring the tie-break."""
    wins = {id(c): 0.0 for c in pool}
    for i, a in enumerate(pool):
        for b in pool[i + 1:]:
            sa, sb = score(a), score(b)
            if sa == sb:
                winner = a if len(a[0]) <= len(b[0]) else b
            else:
                winner = a if sa > sb else b
            wins[id(winner)] += 1
    return max(pool, key=lambda c: (wins[id(c)], score(c), -len(c[0])))


def main():
    winner = pairwise_winner(POOL)[0]
    assert validate(winner), "winning draft failed validation"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(winner)
    print(winner)
    print(f"{len(winner)} characters, 1 sentence")


if __name__ == "__main__":
    main()
