#!/usr/bin/env python3
"""One Perfect Dish: Rendang Daging Sapi (Minangkabau beef rendang).

Prints the recipe and writes it to /output/entry.txt (the make.fun
program/v1 harness reads that file). No dependencies, no network.
"""

import os

RECIPE = """Rendang Daging Sapi - Sumatran beef rendang (4 servings)

Lemongrass, galangal and coconut milk simmer until the beef turns dark, tender and glossy with spiced oil.

Ingredients: 800 g beef chuck, cubed; 400 ml coconut milk; 2 lemongrass stalks, bruised; 3 cm galangal; 3 kaffir lime leaves; 2 bay leaves; 1 tbsp tamarind; 2 tsp palm sugar; salt. Spice paste: 8 dried red chillies, soaked; 6 shallots; 4 garlic cloves; 3 cm ginger; 3 cm turmeric; 1 tsp coriander.

1. Blend the spice paste smooth with a splash of water.
2. Fry in oil on medium heat 5 minutes, until fragrant and dark.
3. Add beef, lemongrass, galangal, lime and bay leaves; stir to coat.
4. Add coconut milk, tamarind and palm sugar; bring to a gentle simmer.
5. Cook uncovered on low 2.5-3 hours, stirring every 15 minutes, until thick and the oil separates.
6. Keep going until dark brown and almost dry, the beef fork-tender. Salt to taste.

Serve hot over steamed rice. Rich, caramelised, sweet-hot - even better the next day."""


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    print(text, end="")
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
