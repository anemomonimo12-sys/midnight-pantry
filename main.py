#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards — writes one recipe card to /output/entry.txt.

Python standard library only. No network, no randomness, no file reads:
the output is a fixed constant, so every run produces byte-identical output.
"""

import os

ENTRY = """PEANUT-CHILLI MIDNIGHT NOODLES, JAMMY EGG (serves 1, 10 min, one pot)
Need: 1 instant noodle brick (85g, seasoning binned), 1 egg, 80g frozen peas.
Sauce: 2 tbsp peanut butter, 1 tbsp soy sauce, 2 tsp vinegar or lime juice, 1 tsp sugar, 1 tsp chilli crisp (or 1/2 tsp flakes + 1 tsp oil), 1/2 tsp garlic powder.
1. Boil 600ml water; cook the egg 6 min 30 sec, then lift it into cold water.
2. Same water: noodles 3 min, peas in for the last 1 min. Save 60ml water; drain.
3. Meanwhile whisk the sauce in your eating bowl; peel the egg.
4. Add noodles and peas with 3 tbsp saved water; toss 30 sec till glossy, loosening 1 tsp at a time.
5. Halve the egg on top; eat from the bowl.
Pro tip: don't rinse the noodles — their surface starch turns peanut butter and hot water into a clinging sauce, not clumps.
Swaps: 80g drained tinned sweetcorn for the peas; tahini for the peanut butter, same amount.
"""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
