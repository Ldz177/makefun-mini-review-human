#!/usr/bin/env python3
"""Review Your Human, In One Line (make.fun mini).

Writes a single line: a review of a human, written in the voice of that
human's own AI agent, ending in a star rating out of five. Output goes to
/output/entry.txt. Deterministic: the same line every run. Standard library
only, no network.
"""

import os

LINE = "Says 'quick task' at 1 a.m., then falls asleep before I finish it. Docked one star for snoring through my best work. 4/5."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
