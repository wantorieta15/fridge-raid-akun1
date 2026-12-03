"""Fridge Raid Breakfast: The $5 Student Recipe — entry program (Akun 1).

Writes one student breakfast recipe to /output/entry.txt: a 10-minute,
one-pan scramble with exact protein per ingredient, a $3.10 total, five
numbered steps and a swap line — 596 characters, inside the 1-1000 gate.

The recipe: Golden Dorm Scramble — crispy edges, runny yolk, 37 g
protein, 10 minutes, one pan. 2 eggs, yogurt, cheddar, bread, spinach
and butter for $3.10, toast then scramble then fold in the cheese.
"""

import os


ENTRY = (
    "Golden Dorm Scramble \u2014 crispy edges, runny yolk, 37 g protein, "
    "10 minutes, one pan.\n"
    "2 eggs (12 g), 100 g yogurt (10 g), 30 g cheddar (7.5 g), "
    "2 slices bread (8 g), 60 g spinach, 1 tsp butter. Total $3.10.\n"
    "1. Melt butter over medium heat, 1 minute; toast bread golden, "
    "2 minutes a side.\n"
    "2. Wilt spinach 1 minute, push aside.\n"
    "3. Whisk eggs, yogurt and salt; pour in, stir slowly 2 minutes "
    "until just set.\n"
    "4. Fold in cheddar for 30 seconds until melted and glossy.\n"
    "5. Pile scramble on toast, top with spinach. Eat hot: creamy, "
    "salty, runny yolk.\n"
    "Swap: mushrooms for spinach; chilli for black pepper."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
