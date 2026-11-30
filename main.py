"""One-line entry: Defend Your Weirdest Food Combo in One Line.

Writes a single line defending a weird food combination (max 199
characters) to /output/entry.txt (stdlib only, no input).
"""

import os

# Defense construction: name the pairing up front, then give a concrete
# reason it works (salty crunch cutting sticky richness — texture and
# contrast), and close with a witty image of the sandwich arguing with
# itself and winning, so the reader wants a bite.
LINE = "Peanut butter and pickles belong together: the salty crunch cuts the sticky richness, like a sandwich that argues with itself and wins."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
