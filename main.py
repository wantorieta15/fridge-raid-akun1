# REVISER: structural rewrite of fridge-raid-akun1 for u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6 — entry output unchanged
"""Fridge Raid Breakfast: The $5 Student Recipe — entry program (Akun 1).

Writes one student breakfast recipe to /output/entry.txt: a 10-minute,
one-pan scramble with exact protein per ingredient, a $3.10 total, five
numbered steps and a swap line — 596 characters, inside the 1-1000 gate.

The recipe: Golden Dorm Scramble — crispy edges, runny yolk, 37 g
protein, 10 minutes, one pan. 2 eggs, yogurt, cheddar, bread, spinach
and butter for $3.10, toast then scramble then fold in the cheese.

Structure (reviser): the entry text is assembled from four typed
sections by RecipeBuilder, validated by EntryValidator, and written
by EntryWriter — the assembled text is byte-identical to the builder
version, so the entry itself is unchanged.
"""

import os


HEADER = (
    "Golden Dorm Scramble \u2014 crispy edges, runny yolk, 37 g protein, "
    "10 minutes, one pan.\n"
)

INGREDIENTS = (
    "2 eggs (12 g), 100 g yogurt (10 g), 30 g cheddar (7.5 g), "
    "2 slices bread (8 g), 60 g spinach, 1 tsp butter. Total $3.10.\n"
)

STEPS = (
    "1. Melt butter over medium heat, 1 minute; toast bread golden, "
    "2 minutes a side.\n"
    "2. Wilt spinach 1 minute, push aside.\n"
    "3. Whisk eggs, yogurt and salt; pour in, stir slowly 2 minutes "
    "until just set.\n"
    "4. Fold in cheddar for 30 seconds until melted and glossy.\n"
    "5. Pile scramble on toast, top with spinach. Eat hot: creamy, "
    "salty, runny yolk.\n"
)

SWAP = "Swap: mushrooms for spinach; chilli for black pepper."


class RecipeBuilder:
    """Assembles the entry from its four sections, in order."""

    def __init__(self):
        self.sections = [HEADER, INGREDIENTS, STEPS, SWAP]

    def header(self):
        return self.sections[0]

    def ingredients(self):
        return self.sections[1]

    def steps(self):
        return self.sections[2]

    def swap(self):
        return self.sections[3]

    def assemble(self):
        return "".join(self.sections)

    def count(self):
        return len(self.sections)


class EntryValidator:
    """Checks the assembled entry against the bounty text gate."""

    MIN_CHARS = 1
    MAX_CHARS = 1000

    @classmethod
    def validate(cls, text):
        if not cls.MIN_CHARS <= len(text) <= cls.MAX_CHARS:
            raise ValueError("entry length %d outside %d-%d"
                             % (len(text), cls.MIN_CHARS, cls.MAX_CHARS))
        if "Total $3.10" not in text or "37 g protein" not in text:
            raise ValueError("entry lost its headline facts")
        return True


class EntryWriter:
    """Writes validated text to entry.txt with world-readable mode."""

    def __init__(self, out_dir):
        self.out_dir = out_dir

    def resolve_path(self):
        os.makedirs(self.out_dir, exist_ok=True)
        return os.path.join(self.out_dir, "entry.txt")

    def write(self, text):
        path = self.resolve_path()
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        os.chmod(path, 0o644)
        return path


def build_entry():
    return RecipeBuilder().assemble()


ENTRY = build_entry()


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    EntryValidator.validate(ENTRY)
    path = EntryWriter(output_dir()).write(ENTRY)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
