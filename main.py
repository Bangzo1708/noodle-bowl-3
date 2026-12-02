#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — round 3 entry.

Writes one complete upgraded instant-noodle recipe to /output/entry.txt.
Deterministic, stdlib only, no network, no randomness, no clock.
"""

import os

RECIPE = (
    "SMOKY TOMATO-PAPRIKA PORK BOWL — 1 pack instant noodles, sachet kept.\n\n"
    "BROTH: 400 ml water, sachet, 1 tbsp tomato paste, 1 tsp smoked paprika, "
    "1/2 tsp chilli flakes, 1 tsp sugar, 1 tsp rice vinegar, 1 tsp sesame oil.\n\n"
    "PROTEIN: 100 g pork mince, 1 crushed garlic clove, 1/2 tsp soy sauce; "
    "fry 4 min on high until crisp.\n\n"
    "VEG: 4 tbsp sweetcorn, charred 2 min in a dry pan; 1 spring onion, sliced.\n\n"
    "EGG: 1 egg, boiled 6 min, cooled 1 min, halved — jammy yolk.\n\n"
    "TOPPINGS: 1 tbsp pickled red onion, 1 tsp crispy garlic.\n\n"
    "METHOD: 1) Boil water with sachet, paste, paprika, chilli, sugar, vinegar; "
    "simmer 1 min, medium. 2) Add noodles, cook 2 min 30 sec. 3) Fry "
    "mince, char corn. 4) Serve topped with mince, corn, egg, onion, garlic.\n\n"
    "VARIATIONS: (1) Pork → 100 g mushrooms fried with paprika. (2) Stir in "
    "2 tbsp cream — smoky rosé bowl.\n\n"
    "TIPS: (1) Noodles 30 sec under pack time — they finish in the broth. "
    "(2) Let a few kernels blacken — the smoky backbone. "
    "(3) Onion on last, for crunch and acid."
)


def main() -> None:
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, f"recipe length {len(text)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
