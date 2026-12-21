#!/usr/bin/env python3
"""Kitchen perfumery entry: a Good Girl inspired-by DIY recipe.

Writes the finished recipe text to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output), after validating length, notes, gram totals and
that the text carries no control characters.
"""

import os

ENTRY = """Good Girl, Inspired: Kitchen Perfumery (30.0 g)
Original inspired-by blend, not the proprietary formula. Cosmetic-grade pre-diluted accords/absolutes, within supplier limits; never raw bitter-almond oil.
OPENING: almond accord 0.6 g, coffee absolute 0.7 g (1.3 g).
HEART: tuberose absolute 0.6 g, jasmine sambac absolute 0.5 g (1.1 g).
BASE: cacao absolute 0.5 g, tonka bean absolute 0.7 g, vanilla absolute 0.9 g (2.1 g).
Scent 4.5 g + perfumer's alcohol 25.5 g = 30.0 g (15%).
Bright tuberose-jasmine heart, coffee-cacao middle, sweet almond-tonka-vanilla base.
1. Gloves on, ventilated, no flame nearby. Tare a clean glass bottle on a 0.1 g scale.
2. Weigh base, heart, then opening; swirl after each.
3. Add alcohol, cap, shake 30 seconds, label ingredients/date.
4. Macerate 14 days dark, shaking daily; cure/rest 3 days; test on paper.
Patch test: one drop inside the elbow, wait 24 hours; do not use if red, itchy or stinging. Keep from flame, eyes, broken skin and children; do not drink."""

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
SCENT_GRAMS = [0.6, 0.7, 0.6, 0.5, 0.7, 0.5, 0.9]
ALCOHOL_GRAMS = 25.5

EXPECTED_FRAGMENTS = [
    "almond accord 0.6 g",
    "coffee absolute 0.7 g",
    "tuberose absolute 0.6 g",
    "jasmine sambac absolute 0.5 g",
    "tonka bean absolute 0.7 g",
    "cacao absolute 0.5 g",
    "vanilla absolute 0.9 g",
    "Scent 4.5 g",
    "alcohol 25.5 g = 30.0 g",
    "Macerate 14 days",
    "cure/rest 3 days",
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
    if scent_total != 4.5:
        raise ValueError("scent total is not 4.5 g: " + str(scent_total))
    grand_total = round(scent_total + ALCOHOL_GRAMS, 1)
    if grand_total != 30.0:
        raise ValueError("grand total is not 30.0 g: " + str(grand_total))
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
