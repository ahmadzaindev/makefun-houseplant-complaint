"""Houseplant's One-Line Complaint: pick the driest text a plant could send.

Five candidate lines are scored against the published judge brief:
on-subject (a houseplant texting after a week unwatered) first, then the
size of the laugh, the plant's own voice, how felt the week of neglect
is, and tight phrasing. The winner is written to entry.txt (gate:
1-160 characters).
"""

import os

# (line, laugh, voice, neglect_felt) -- hand-rated 0..10 per candidate.
CANDIDATES = [
    (
        "It's been a week. I've written my will: the good sunlight goes "
        "to the fern; you inherit the crispy leaf.",
        9, 9, 10,
    ),
    (
        "Day 7 without water: I've started telling the succulent you're "
        "dead too, so she stops asking about you.",
        9, 8, 9,
    ),
    (
        "Seven days dry. I've stopped wilting for sympathy -- now I'm "
        "just rehearsing.",
        8, 9, 8,
    ),
    (
        "You watered the fake plant on Tuesday. I've seen things, and "
        "none of them were water.",
        8, 8, 7,
    ),
    (
        "Hi. Quick update from the windowsill: I am now legally a "
        "tumbleweed with abandonment issues.",
        7, 7, 8,
    ),
]

MAX_CHARS = 160


def score(candidate):
    """Weigh a line the way the brief does; shorter wins ties."""
    line, laugh, voice, neglect = candidate
    if not 1 <= len(line) <= MAX_CHARS:
        return -1.0
    tightness = 10.0 - len(line) / 40.0  # one-breath text, no padding
    return laugh * 4 + voice * 2 + neglect * 2 + tightness


def main():
    # Deterministic: exact score ties go to the shorter line.
    winner = max(CANDIDATES, key=lambda c: (score(c), -len(c[0])))[0]
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(winner + "\n")
    print(winner)
    print(f"({len(winner)} chars, gate max {MAX_CHARS})")


if __name__ == "__main__":
    main()
