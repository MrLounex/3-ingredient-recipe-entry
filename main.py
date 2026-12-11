"""One expensive-tasting recipe, exactly three ingredients, one line.

Eggs, white miso and butter do all the work: miso brings savoury
depth, brown butter brings nutty richness, and a slow, gentle
scramble keeps everything silky. The line names the dish, gives
exact amounts, the one cooking step with its timing, and the
payoff, in exactly 160 characters (the bounty limit).
"""

import os

RECIPE = (
    "Miso brown-butter eggs: whisk 3 eggs with 1 tbsp white miso, "
    "scramble low in 30g foaming brown butter 90s till silky and "
    "glossy; tastes like fancy hotel brunch."
)


def write_entry():
    assert len(RECIPE) <= 160, len(RECIPE)
    target_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    write_entry()
