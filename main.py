"""One-liner entry for the "Your Fridge's Worst Advice" contest.

The line this program submits, spoken as advice from the fridge itself:
The milk expired three days ago, but so did your New Year's resolution — and unlike the milk, nobody's checking. Drink up, legend.
"""

import os

LINE = "The milk expired three days ago, but so did your New Year's resolution — and unlike the milk, nobody's checking. Drink up, legend."


def main():
    """Write the entry line to entry.txt inside the output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

# Revised: kept the entry writer minimal so the submitted line stays exact.
