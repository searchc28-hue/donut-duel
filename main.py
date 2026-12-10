"""Donut Duel entry: Brown-Butter Vanilla Bean Donuts.

Writes the recipe to /output/entry.txt. The bounty caps the output at
1000 characters, so build_entry() asserts the limit before anything
is written -- a recipe that overflows fails loudly instead of being
silently truncated by the judge.
"""

import os

MAX_CHARS = 1000  # bounty output limit
OUTPUT_PATH = "/output/entry.txt"

RECIPE = """BROWN-BUTTER VANILLA BEAN DONUTS (12)
Dough: 500g bread flour, 60g sugar, 7g instant yeast, 8g salt, pinch nutmeg, 240ml warm milk (38C), 2 eggs + 1 yolk, 60g butter browned amber and cooled, 1 tsp vanilla bean paste.
1. Whisk flour, sugar, yeast, salt, nutmeg. Add milk, eggs, vanilla; mix 2 min. Knead 8 min, adding butter a spoon at a time, until glossy and stretchy (windowpane test).
2. Cover; rise 60-75 min at 24C until doubled. Chill 30 min: cold dough cuts cleanly and fries less greasy.
3. Roll 12mm thick on floured bench. Cut 8cm rounds, 3cm holes. Rest on floured parchment squares 30-40 min until puffy; a fingertip dent should spring back halfway.
4. Heat 1L neutral oil to 175C (thermometer, not guesswork). Fry 2-3 at a time, 60-75 sec per side, deep gold with a pale ring. Drain on a rack 2 min.
Glaze: whisk 250g powdered sugar, 60ml milk, 1 tsp vanilla, pinch salt, 15g melted brown butter. Dip warm donuts once, set 10 min. Eat within 4 hours; 8 sec microwave revives leftovers."""

def build_entry() -> str:
    """Return the final recipe text exactly as submitted."""
    assert len(RECIPE) <= MAX_CHARS, f"recipe is {len(RECIPE)} chars, limit {MAX_CHARS}"
    return RECIPE


def write_entry() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    write_entry()
