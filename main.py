#!/usr/bin/env python3
"""One-Liner Laughs — writes a single funny line to /output/entry.txt.

The joke: a GPS that stops navigating the road and starts navigating
your life choices. Setup, then a payoff the reader did not see coming.
Only the standard library is used; the output is fully deterministic.
"""

import os

LINE = "My GPS rerouted me through my ex's street and said: 'Recalculating your life choices.'"


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("line must be 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
