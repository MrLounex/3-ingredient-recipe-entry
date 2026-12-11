"""The 3-Ingredient Home Recipe That Tastes Expensive: prints one recipe line.

Three ingredients only (eggs, white miso, butter), with exact amounts and
method, in a single line of 170 characters. Judged on taste appeal,
clarity, and simplicity, so the line leads with the dish name, gives the
amounts, the one cooking step with its timing, and the payoff.
"""
import os

LINE = (
    "Miso brown-butter eggs: whisk 3 eggs with 1 tbsp white miso, scramble "
    "low in 30g foaming brown butter 90 seconds until silky and glossy; "
    "tastes like a fancy hotel brunch."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
