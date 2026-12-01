#!/usr/bin/env python3
"""The Dinner Table Argument Line -- make.fun bounty entry.

Writes one plain-text sentence to /output/entry.txt: an unpopular food
opinion sharp enough to start an argument at any dinner table. One line,
no arguments, deterministic output.
"""

import os

LINE = "The only thing drier than this turkey is the apology I'll get for saying so."

# Competition caps: one plain-text sentence, 1 to 180 characters.
assert 1 <= len(LINE) <= 180 and "\n" not in LINE

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read it back: the file the judge reads must hold exactly this line.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        assert f.read() == LINE
    print(LINE)


if __name__ == "__main__":
    main()
