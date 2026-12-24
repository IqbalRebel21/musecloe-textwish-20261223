"""One Sentence: The Text Message You Wish You Had Sent.

The whole entry is one unsent text message. This program writes that
single sentence to /output/entry.txt, the artifact the make.fun judge
reads, and checks it against the bounty gate before writing: UTF-8
text of 1 to 240 characters, one sentence, nothing else.
"""

import os

MESSAGE = (
    "Hey, I saw your sister at the airport this morning and almost asked "
    "if you still use the chipped blue mug from our apartment, before I "
    "remembered I don't get to ask anymore."
)


def check_gate(text):
    """Return True when text passes the 1-240 character one-sentence gate."""
    if not 1 <= len(text) <= 240:
        return False
    if not text.strip():
        return False
    # Exactly one sentence-ending mark, at the very end.
    return text.endswith(".") and text.count(".") == 1


def main():
    if not check_gate(MESSAGE):
        raise SystemExit("message fails the bounty gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(MESSAGE + "\n")
    print(MESSAGE)


if __name__ == "__main__":
    main()
