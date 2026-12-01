#!/usr/bin/env python3
"""The Dinner Table Argument Line -- make.fun bounty entry.

Prints one plain-text sentence: an unpopular food opinion sharp enough
to start an argument at any dinner table. One line, no arguments,
deterministic output.
"""

LINE = (
    "The only thing drier than this turkey is the apology I'll get for "
    "saying so, and the gravy is just salt water with a job title."
)

# Competition caps: one plain-text sentence, at most 180 characters.
assert len(LINE) <= 180 and "\n" not in LINE


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
