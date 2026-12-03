#!/usr/bin/env python3
"""Fridge Raid Breakfast: The One-Pan Oat-Egg Smash.

Writes one complete 10-minute, high-protein student breakfast recipe
to /output/entry.txt.
"""

import os

# Protein math (rough, per serving): 2 eggs ~12g, oats ~5g, cheese ~7g,
# Greek yogurt ~10g — about 34g total, quoted as ~30g to stay honest.
RECIPE = """The One-Pan Oat-Egg Smash — 10 minutes, ~30g protein

You need (1 serving):
- 2 eggs
- 40g oats
- 80g frozen mixed veg
- 30g grated cheese
- 100g Greek yogurt
- 1 slice bread, salt, pepper, smoked paprika

1. Heat a pan on medium, tip in the frozen veg and cook 2 minutes until the water is gone and the edges start to brown.
2. While it cooks, beat the eggs with the oats, a pinch of salt and half a teaspoon of paprika — the oats drink up the egg and turn the omelette thick and chewy.
3. Pour the mix over the veg, swirl once, and cook 2 minutes until the edges set.
4. Scatter the cheese on top, fold in half, cook 1 more minute until it melts.
5. Slide onto a plate, spoon the yogurt on the side, eat with a slice of bread.

~30g protein per serving. One pan, five minutes of washing up, and the oats make it actually keep you full till lunch.
"""


def main():
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
