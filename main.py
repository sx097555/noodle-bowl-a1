#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — make.fun entry.

Turns one pack of instant noodles into a proper 15-minute bowl: a
richer broth, real protein, vegetables, a jammy egg, and two variations.
Writes the full recipe to /output/entry.txt and prints it to stdout.
"""

import os
import sys

RECIPE = (
    "THE 15-MINUTE UPGRADED NOODLE BOWL\n"
    "\n"
    "Broth: 500ml water + seasoning packet, 1 tsp soy sauce, 1 tsp "
    "sesame oil, 1/2 tsp chili crisp, 1 tsp peanut butter. Simmer 3 min "
    "on medium heat.\n"
    "\n"
    "Protein: 1 egg, soft-boiled 6.5 min, ice bath 1 min, halved. 60g "
    "ham or leftover chicken, warmed 1 min in broth.\n"
    "\n"
    "Vegetables: 40g spinach, 30g mushrooms, 2 spring onions, chopped.\n"
    "\n"
    "Noodles: 1 pack (80g). Cook separately in 1L boiling water "
    "2 min 30 sec, drain, rinse 5 sec in hot water.\n"
    "\n"
    "Build: noodles in the bowl, hot broth over, top with egg, meat, "
    "spinach, mushrooms, spring onions, sesame seeds.\n"
    "\n"
    "Variant 1 — Spicy miso: swap peanut butter for 1 tbsp miso, add "
    "extra chili crisp.\n"
    "Variant 2 — Breakfast bowl: add a fried egg and 30g grated cheese, "
    "skip spinach.\n"
    "\n"
    "Tricks: (1) Cook noodles apart from the broth — they never soak up "
    "the soup and go soggy. (2) Add sesame oil and peanut butter off the "
    "heat for a creamy body. (3) Serve at once, noodles first; egg and "
    "greens stay hot in the broth."
)


def main() -> None:
    text = RECIPE
    if not 1 <= len(text) <= 1000:
        print(f"recipe is {len(text)} chars, must be 1-1000", file=sys.stderr)
        sys.exit(1)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Local run without a harness /output dir: write next to main.py.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    print(text)
    print(f"\n[{len(text)} chars]")


if __name__ == "__main__":
    main()
