#!/usr/bin/env python3
"""The Dog Reviews the Mailman — one funny one-line review, in the dog's voice.

The program writes a single review line to /output/entry.txt: a dog
rating the mailman one star. The mailman trespasses every day, smells
of every other dog on the block, and shoves paper through the dog's own
door — so the dog barks him off the porch, and the chase home is the
best part of the day. Grievance, suspicion, and a small triumph, with
the turn at the end.

Deterministic, standard library only, no network, no input files.
"""

import os

REVIEW = (
    "One star. He trespasses daily, smells like a hundred other dogs, "
    "and shoves paper through MY door \u2014 so I barked him clean off "
    "the porch, and honestly, watching him run was the best part of my day."
)


def main() -> None:
    text = REVIEW
    # Gate: /output/entry.txt must be UTF-8 text of 1-200 characters,
    # a single line, not only whitespace. This line is 196 characters.
    if len(text) < 1 or len(text) > 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
