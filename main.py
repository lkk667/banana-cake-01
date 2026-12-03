#!/usr/bin/env python3
"""Write the one-pound banana cake recipe to /output/entry.txt.

The recipe is a complete classic banana cake built on one pound each of
flour, butter, sugar, eggs and very ripe bananas, with every amount repeated
in grams, mixing and baking steps with times and temperatures, two variation
ideas and three fail-proof tips. It is 997 characters, inside the gate's
1 to 1000 character limit, so the judge sees the whole cake.
"""

import os

RECIPE = 'One-Pound Banana Cake\n\n1 lb (454 g) plain flour; 1 lb (454 g) soft butter; 1 lb (454 g) caster sugar; 1 lb (454 g) eggs, about 8 large, beaten; 1 lb (454 g) very ripe bananas, mashed; 2 tsp baking powder; 1 tsp bicarb soda; 1 tsp vanilla; pinch of salt.\n\nHeat oven to 180C (160C fan / 350F). Grease and line a 23 cm tin. Cream butter and sugar till pale, 4 minutes. Beat in eggs bit by bit, then vanilla. Fold in the mashed bananas. Sift in flour, baking powder, soda and salt; fold gently until just combined. Spoon into the tin, level the top. Bake 55-60 minutes until deep gold and a skewer comes out clean. Cool in the tin 10 minutes, then on a rack.\n\nVariations: fold in 100 g dark chocolate chips, or swap 50 g flour for cocoa and top with cream-cheese frosting.\n\nTips: (1) Use black-spotted, soft bananas - under-ripe fruit gives no flavour. (2) Do not over-mix once flour is in, or the crumb turns tough. (3) If the top browns early, cover loosely with foil and bake on to the skewer test.'


def check_gate(text, limit):
    """Refuse an entry the gate would reject: not UTF-8 text of 1..limit chars."""
    if not 1 <= len(text) <= limit or not text.strip():
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-{limit}")


check_gate(RECIPE, 1000)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    # Read the entry back and prove the gate would accept it: UTF-8 text
    # of 1 to 1000 characters, not only white space.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    check_gate(written, 1000)
    assert written == RECIPE, "written entry differs from the recipe"


if __name__ == "__main__":
    main()
