#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — make.fun entry.

Writes the upgraded one-pack noodle recipe to /output/entry.txt.
"""

import os

ENTRY = (
    "UPGRADED ONE-PACK NOODLES \u2014 1 pack chicken ramen. Broth: seasoning sachet + 1 tsp miso, "
    "1 tsp sesame oil, 1 tsp chilli crisp, 1 crushed garlic clove, juice of 1/2 lime in 400 ml water. Add: 1 egg, 4 sliced "
    "fish balls, 1 spring onion, 30 g shredded cabbage. Steps: boil water with the garlic 2 min; stir in noodles and "
    "seasoning, 3 min on medium heat; add fish balls and cabbage, 1 min; crack in egg, lid on, off "
    "heat 2 min; serve with sesame oil and chilli crisp. Variations: (1) swap fish balls for 50 g "
    "leftover chicken + 1 tsp peanut butter; (2) swap lime for 1 tsp rice vinegar + a pinch of sugar. "
    "Tips: (1) use only 400 ml water so the broth stays rich; (2) egg off the heat gives a jammy yolk, "
    "not rubber; (3) eat at once \u2014 noodles go soggy in 5 min; (4) crush the garlic into the water first so the broth carries it."
)

LIMIT = 1000


def main() -> None:
    line = ENTRY.strip()
    assert 1 <= len(line) <= LIMIT, f"entry length {len(line)} outside 1..{LIMIT}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
