#!/usr/bin/env python3
"""Kitchen perfumery entry: a Good Girl inspired-by DIY recipe.

Writes the finished recipe text to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output), after validating length, notes, gram totals and
that the text carries no control characters.
"""

import os

ENTRY = """Good Girl-Inspired Kitchen Perfume (50.0 g, 20%)
Original inspired-by blend. Cosmetic-grade pre-diluted accords/absolutes, within supplier limits; never raw bitter-almond oil.
HEART 3.6 g (36%): tuberose absolute 2.0 g, jasmine sambac absolute 1.6 g.
MIDDLE 2.0 g (20%): coffee absolute 1.2 g, cacao absolute 0.8 g.
BASE 4.4 g (44%): almond accord 1.0 g, tonka bean absolute 1.4 g, vanilla absolute 2.0 g.
Scent 10.0 g + perfumer's alcohol 40.0 g = 50.0 g (20%).
Bright dominant tuberose-jasmine heart, coffee-cacao middle, sweet almond-tonka-vanilla base.
1. Gloves on, ventilated, no flame. Tare clean glass bottle on 0.1 g scale.
2. Weigh vanilla, tonka, almond, cacao, coffee, jasmine, tuberose; swirl after each. Check: 10.0 g.
3. Add alcohol to 50.0 g, cap, shake 30 seconds, label/date.
4. Macerate 14 days dark, shaking daily; cure 3 days; paper test.
Patch test: one drop inside elbow, wait 24 hours; skip if red/itchy/stinging. Avoid flame/eyes/broken skin/children; do not drink."""

NOTES = [
    "almond",
    "coffee",
    "tuberose",
    "jasmine sambac",
    "tonka bean",
    "cacao",
    "vanilla",
]

# Scent grams in note order above, plus the perfumer's alcohol.
SCENT_GRAMS = [1.0, 1.2, 2.0, 1.6, 1.4, 0.8, 2.0]
ALCOHOL_GRAMS = 40.0

EXPECTED_FRAGMENTS = [
    "HEART 3.6 g (36%)",
    "MIDDLE 2.0 g (20%)",
    "BASE 4.4 g (44%)",
    "almond accord 1.0 g",
    "coffee absolute 1.2 g",
    "tuberose absolute 2.0 g",
    "jasmine sambac absolute 1.6 g",
    "tonka bean absolute 1.4 g",
    "cacao absolute 0.8 g",
    "vanilla absolute 2.0 g",
    "Check: 10.0 g",
    "Add alcohol to 50.0 g",
    "Scent 10.0 g",
    "alcohol 40.0 g = 50.0 g",
    "Macerate 14 days",
    "cure 3 days",
    "Patch test",
    "wait 24 hours",
]


# Method: validate the fixed recipe (length, notes, gram totals, safety
# fragments) before atomically writing entry.txt, so output never drifts.
def validate(text):
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry length out of range: " + str(len(text)))
    lowered = text.lower()
    for note in NOTES:
        if note not in lowered:
            raise ValueError("missing note: " + note)
    for fragment in EXPECTED_FRAGMENTS:
        if fragment not in text:
            raise ValueError("missing fragment: " + fragment)
    scent_total = round(sum(SCENT_GRAMS), 1)
    if scent_total != 10.0:
        raise ValueError("scent total is not 10.0 g: " + str(scent_total))
    grand_total = round(scent_total + ALCOHOL_GRAMS, 1)
    if grand_total != 50.0:
        raise ValueError("grand total is not 50.0 g: " + str(grand_total))
    for char in text:
        code = ord(char)
        if (code < 32 and code != 10) or code == 127:
            raise ValueError("control character in entry: " + str(code))


def main():
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    tmp_path = target + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(tmp_path, target)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
