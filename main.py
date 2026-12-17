"""Worst advice actually followed: one-line entry.

Revision 3 of 5: always lowball first. The five finalists were
picked
from a 20-candidate pool across four premise clusters; the
champion is committed last. Writes the line to entry.txt under
MAKEFUN_OUTPUT_DIR (default /output) and prints it.
"""

import os

LINE = (
    "My brother Sam said 'always lowball first,' so I offered "
    "$180,000 on a $185,000 house. Someone else paid $186,000. I "
    "rent two streets away."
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
