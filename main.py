#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes the single brutally honest diary line to /output/entry.txt.
Standard library only. Fully deterministic: the same line on every run,
so the two grading runs produce byte-identical output.
"""

import os

LINE = "He has asked me to draft his resignation letter three times and his apology to the team zero times, which tells me exactly what he thinks the problem is."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
