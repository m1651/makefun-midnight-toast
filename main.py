#!/usr/bin/env python3
"""Midnight Toast Recipe Contest entry.

Writes one short toast recipe to /output/entry.txt.
One slice of bread, four pantry ingredients, three minutes.
"""

import os

RECIPE = """Midnight Honey-Soy Butter Toast

One thick slice of white bread, toasted deep gold until the edges crackle.

While it toasts, melt 1 tablespoon salted butter with 1 teaspoon honey and half a teaspoon of soy sauce until it turns glossy and almost caramel -- salty, sweet, and just a little smoky.

Brush it thick over the hot slice so it pools in the craters and soaks in, glistening. Scatter a pinch of sesame seeds on top for a nutty crunch.

Sweet, salty, buttery, with a whisper of umami -- crisp at the edges, soft in the middle, gone in three minutes."""

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {len(RECIPE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
