"""Sell a Comb to a Bald Man in One Line -- make.fun entry.

Writes one sales line (at most 199 characters) to /output/entry.txt.
The line sells something absurd to the person who needs it least: a
mirror to a vampire, priced dead straight, with the laugh landing in
the last few words.
"""

import os

LINE = "A mirror, $7 — see yourself for the first time in 300 years. No reflection? Full refund."


def main():
    # Gate: /output/entry.txt must hold 1-199 characters of UTF-8 text,
    # not only whitespace, and no trailing newline is added.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
