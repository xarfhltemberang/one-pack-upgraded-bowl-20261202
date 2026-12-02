"""One Pack, One Seriously Upgraded Bowl.

Writes a single complete upgraded instant-noodle recipe to /output/entry.txt.
Gate: UTF-8 text, 1-1000 characters, not only whitespace.
Stdlib only.
"""

import os

ENTRY = """SATAY NOODLES FROM ONE PACK
1 pack chicken instant noodles, sachet kept.

BROTH: 1 tbsp peanut butter, 1 tsp white miso, 1 tsp chilli crisp, juice of 1/2 lime, 400 ml water.
PROTEIN: 80 g chicken breast, sliced thin.
VEG: 60 g frozen peas and sweetcorn, 1 spring onion, sliced.
EGG: 1 large egg.
TOPPINGS: 1 tsp toasted sesame seeds.

1. Boil 400 ml water; whisk in sachet, peanut butter and miso, 30 sec.
2. Add chicken; simmer on medium, 3 min.
3. Add noodles, cook 2 min, stirring; add peas and sweetcorn, 1 min more.
4. Meanwhile boil the egg 6 min; cool 1 min, halve.
5. Bowl the noodles, ladle over broth, top with egg, spring onion and sesame. Eat at once.

VARIATIONS: Prawns: swap chicken for 5 frozen prawns, added at step 3, 2 min. Tahini: swap peanut butter for 1 tbsp tahini plus a pinch of sugar.
TIPS: Whisk peanut butter in before the noodles, or it clumps. Cook noodles 30 sec underdone - they finish in the broth. Eat within 5 min, or the noodles go soggy."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
