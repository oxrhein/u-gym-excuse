"""The Funniest Gym Excuse — make.fun one-line entry.

Writes a single excuse line to the kit output directory.
Standard library only; never writes into the repository itself.
"""

import os

LINE = "I can't go to the gym today — my knees filed a formal complaint after I carried twelve bags of groceries in one trip to avoid a second one, and honestly, they have a point."


def main():
    # The sealed gate accepts 1 to 200 characters; refuse to write junk.
    if not 1 <= len(LINE) <= 200:
        raise ValueError("excuse line must be 1-200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
