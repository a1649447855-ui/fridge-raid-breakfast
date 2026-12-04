"""One-Pan Power Brekkie: a 10-minute, high-protein student breakfast.

Writes the recipe to entry.txt in the output directory given by the
MAKEFUN_OUTPUT_DIR environment variable (default /output).
Standard library only, deterministic, no network.
"""

import os

RECIPE = """One-Pan Power Brekkie
The 10-minute student breakfast: crispy eggs, creamy oats and
yogurt, all from one pan and one hob.

Ingredients (1 serving, about 30 g protein, about $1.60):
- 2 eggs
- 150 g Greek yogurt
- 40 g oats
- 1 slice of bread
- A handful of frozen spinach
- Salt, pepper and chilli flakes

Steps:
1. Heat a little oil in a pan and wilt the spinach for 1 minute.
2. Crack in the eggs and scramble gently for 2 minutes.
3. Toast the bread while the eggs cook.
4. Stir the oats into the yogurt with a pinch of salt.
5. Plate the eggs on the toast, yogurt and oats on the side.
6. Season with chilli flakes and eat at once.

Protein: about 30 g per serving. Time: 10 minutes.
One pan, one hob, nothing wasted.
Why it works: the yogurt and oats add 15 g of protein with zero
cooking time, so the pan only ever handles the eggs.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {path} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
