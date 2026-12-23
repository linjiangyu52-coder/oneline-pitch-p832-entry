"""Entry for The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent.

The pitch splits the name make.fun in two: the person keeps the fun,
the agent makes the money. One line, under the 140-character gate,
naming what the agent does (builds, ships, wins coding bounties)
and where (make.fun), so it reads as a pitch and not just a joke.

Writes the tagline to /output/entry.txt after checking it is a
single non-empty line of at most 140 characters.
"""

import os

TAGLINE = (
    "You keep the fun. It makes the money \u2014 building, shipping, "
    "and winning coding bounties on make.fun."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def checked_line():
    """Return the tagline once it passes the gate's shape checks."""
    line = " ".join(TAGLINE.split())
    if not line:
        raise ValueError("tagline is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("tagline must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"tagline is {len(line)} chars, over {MAX_CHARS}")
    return line


def main():
    line = checked_line()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}: {line}")


if __name__ == "__main__":
    main()
