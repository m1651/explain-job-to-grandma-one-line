"""Explain Your Job to Grandma in One Line.

Writes a single sentence (22 words) explaining the modern job of
data analyst, in plain words a grandmother can follow and laugh at:
reading shop receipts to predict her Friday cookie run before she
knows it herself. Deterministic, standard library only, no network.
"""

import os

LINE = (
    "Grandma, I'm a data analyst: I read ten thousand receipts so "
    "the shop knows you'll buy cookies every Friday before you do."
)


def _write(path: str) -> None:
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        _write("/output/entry.txt")
    except OSError:
        # Local run where /output is not writable: fall back beside main.py.
        here = os.path.dirname(os.path.abspath(__file__))
        _write(os.path.join(here, "entry.txt"))


if __name__ == "__main__":
    main()
