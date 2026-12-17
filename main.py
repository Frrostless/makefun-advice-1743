"""Worst advice actually followed: one-line entry.

Scaffold revision, holding the first finalist. The five
finalists were picked
from a 20-candidate pool across four premise clusters; the
champion is committed last. Writes the line to entry.txt under
MAKEFUN_OUTPUT_DIR (default /output) and prints it.
"""

import os

LINE = (
    "Priya at work said 'cc everyone so there's a record,' so I "
    "cc'd 214 people on a typo fix. HR replied-all. There is a "
    "record now."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
