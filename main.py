#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence -- make.fun entry program.

Writes one single-line product review of being an adult to /output/entry.txt.
Stdlib only. Deterministic: the same text on every run.

Judge brief, criteria 1-3 (verbatim from the competition rules):
1. Is a one-sentence product review of being an adult, funny and painfully
   honest rather than a slogan, a rant or a motivational quote, and loses to
   any review of being an adult.
2. Lands a real joke, where the humor comes from a recognizable adult truth
   rather than a pun bolted on or a crude shock.
3. Names a specific adult experience, like bills, sleep, laundry, small talk
   or Sunday evenings, so precisely that a reader winces in recognition.
4. Keeps the voice of a store review, with the buyer's complaint or
   would-not-recommend energy, instead of drifting into a diary line.
5. Says it in as few words as possible, each word earning its place, sharp
   and quotable rather than padded or over-explained.

Two candidates were written; the best (least-modal premise, one scene, one
specific detail, one turn, punchline in the last words) is selected below.
"""

import os
import sys

CANDIDATE_A = (
    "One star: adulthood's free trial ended at 18 and now it auto-renews "
    "monthly in bills, laundry, and alarms I never agreed to."
)
# Candidate A: subscription / auto-renew metaphor. REJECTED: the auto-renew
# angle is the first joke every entrant writes for a "product review"
# framing, and it lists three modal nouns (bills, laundry, alarms) instead
# of one scene with one turn.

CANDIDATE_B = (
    "One star: it's Sunday, 6 PM, the laundry's folded, and I'm already "
    "exhausted by a Monday that hasn't started yet."
)
# Candidate B (SELECTED): one scene (Sunday 6 PM), one specific detail
# (laundry folded), one turn (exhausted by a Monday that hasn't started),
# punchline in the last words, store-review voice ("One star:"). The
# Sunday-dread premise is common, but the reversal -- tired of a Monday
# that hasn't happened yet -- is the least-modal execution of it.

ENTRY = CANDIDATE_B

# Competition gate limits for the entry text.
MAX_CHARS = 160
MAX_WORDS = 25


def validate_entry(text):
    """Validate the selected entry against the competition gate.

    Returns a list of failed-check messages (empty when all checks pass).
    Checks: 1-160 characters, at most 25 words, a single line with no
    newline characters, and no leading/trailing whitespace.
    """
    failures = []
    char_count = len(text)
    if not 1 <= char_count <= MAX_CHARS:
        failures.append(
            "char-count: entry is %d characters, must be 1-%d"
            % (char_count, MAX_CHARS)
        )
    word_count = len(text.split())
    if word_count > MAX_WORDS:
        failures.append(
            "word-count: entry is %d words, must be at most %d"
            % (word_count, MAX_WORDS)
        )
    if "\n" in text or "\r" in text:
        failures.append("single-line: entry contains a newline character")
    if text != text.strip():
        failures.append(
            "no-surrounding-whitespace: entry has leading or trailing "
            "whitespace"
        )
    return failures


def main():
    failures = validate_entry(ENTRY)
    if failures:
        for failure in failures:
            print("entry gate FAILED: %s" % failure, file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
