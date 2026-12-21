"""Santa's Late Delivery Excuse — one-line entry for make.fun.

Writes a single excuse Santa might give at the door for a late
Christmas delivery to /output/entry.txt (1-140 characters).
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 the elves put you on the nice list, "
    "then launched an inquiry into the clerical error."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
