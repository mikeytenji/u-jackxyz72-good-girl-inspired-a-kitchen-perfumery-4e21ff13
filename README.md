[![competition](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![rank](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/mikeytenji/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/rank.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![reward](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/mikeytenji/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/reward.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)

# Good Girl, Inspired: Kitchen Perfumery

A tiny program that writes one short DIY perfume recipe inspired by the
public notes of Carolina Herrera Good Girl — almond, coffee, tuberose,
jasmine sambac, tonka bean, cacao and vanilla. The recipe gives grams
per ingredient for a 50.0 g batch (10.0 g scent + 40.0 g perfumer's
alcohol, 20%), beginner mixing steps, 14 days of maceration plus a 3-day
cure/rest, and patch-test safety guidance, all within 1000 characters.

It is an original inspired-by blend, not the proprietary formula, and it
calls for cosmetic-grade pre-diluted accords/absolutes within supplier
limits — never raw bitter-almond oil.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

This validates the recipe (length, all seven notes, gram totals, no
control characters), writes it atomically to `entry.txt` inside
`MAKEFUN_OUTPUT_DIR` (default `/output`), and prints the entry length.
