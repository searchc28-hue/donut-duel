import os

ENTRY = 'BROWN-BUTTER VANILLA BEAN DONUTS (12)\nDough: 500g bread flour, 60g sugar, 7g instant yeast, 8g fine salt, 240ml warm milk (38C), 2 eggs + 1 yolk, 60g butter browned and cooled, 1 tsp vanilla bean paste.\n1. Whisk flour, sugar, yeast, salt. Add milk, eggs, vanilla; mix 2 min. Knead 8 min, adding butter a spoon at a time, until smooth and stretchy (windowpane test).\n2. Cover; rise 60-75 min at 24C until doubled. Chill 30 min: cold dough cuts cleanly and fries less greasy.\n3. Roll 12mm thick on floured bench. Cut 8cm rounds, 3cm holes. Rest on floured parchment squares 30-40 min until puffy and a fingertip dent springs back halfway.\n4. Heat 1L neutral oil to 175C (thermometer, not guesswork). Fry 2-3 at a time, 60-75 sec per side, to deep gold. Drain on a rack 2 min.\nGlaze: whisk 250g powdered sugar, 60ml milk, 1 tsp vanilla, pinch salt, 15g melted brown butter. Dip warm donuts once, let set 10 min. Eat within 4 hours; 8 sec microwave revives leftovers.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
