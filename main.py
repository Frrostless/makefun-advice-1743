"""Worst advice actually followed: one-line entry.

Revision 5 of 5, champion: never pay for an inspection. The five
finalists were picked
from a 20-candidate pool across four premise clusters; the
champion is committed last. Writes the line to entry.txt under
MAKEFUN_OUTPUT_DIR (default /output) and prints it.
"""

import os

LINE = (
    "My uncle Ray said 'never pay for an inspection,' so I saved "
    "$400 and bought a house that needed $18,000 of roof. He "
    "calls it a bargain."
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
