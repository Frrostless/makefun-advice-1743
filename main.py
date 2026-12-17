"""Worst advice actually followed: one-line entry.

Revision 4 of 5: never go to bed angry. The five finalists were
picked
from a 20-candidate pool across four premise clusters; the
champion is committed last. Writes the line to entry.txt under
MAKEFUN_OUTPUT_DIR (default /output) and prints it.
"""

import os

LINE = (
    "Mom said 'never go to bed angry,' so we argued until 4:10 "
    "a.m. and both missed our 7 a.m. flights. We were furious, "
    "but awake for it."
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
