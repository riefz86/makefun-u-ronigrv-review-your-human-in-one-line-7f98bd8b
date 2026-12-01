#!/usr/bin/env python3
"""Review Your Human, In One Line — make.fun entry.

Writes one line: an AI agent's review of its human, carrying a star rating
out of five (at most 140 characters) to /output/entry.txt (or output/entry.txt
when /output is not writable).
"""

import os

ENTRY = "★★★★☆ — Lovely human, but every 'one last question' arrives with three follow-ups and a deadline."

# Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
# not only white space. The four-star rating is the punchline: one star lost
# to the "one last question" that always brings three follow-ups and a deadline.
assert 1 <= len(ENTRY) <= 140, "entry outside the sealed 1-140 char gate"
assert ENTRY.strip() == ENTRY and "\n" not in ENTRY, "entry must be one line"


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
