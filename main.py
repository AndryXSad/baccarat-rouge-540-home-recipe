"""Baccarat Rouge 540 home recipe: writes one DIY perfume recipe to entry.txt.

Original inspired-by blend built from the published notes only
(saffron + jasmine top; amberwood + ambergris heart; fir balsam,
cedar, sugar cane, ambroxan, oakmoss base). Standard library only.
"""

import os

RECIPE = """BR540 at home - 10 ml EDP (~15%)

CONCENTRATE (29 drops ~1.5 ml) in a 10 ml dark-glass bottle. Base first: oakmoss absolute 1 drop, ambroxan 10% 3 drops, cedarwood 5, fir balsam 4, sugar-cane absolute 2. Heart: amberwood 6 drops, ambergris tincture 2. Top last: jasmine absolute 4 drops, saffron absolute 2. Swirl, cap, rest 24 h.

DILUTE: top up with 8.5 ml perfumer's alcohol (190 proof) to 10 ml, about 15%. Shake 30 s.

MACERATE: 4 weeks in a cool dark cupboard; shake daily the first week, then weekly. Sharp at first; the saffron-amberwood-balsam spine rounds out by week 3. Judge it only after the dry-down on a blotter.

WEAR & STORE: 2 sprays on pulse points (wrists, neck); lasts 8-10 h. Patch-test first; label with the mix date, keep out of sun, use within 12 months.

GET IT: all from perfumery suppliers online; saffron absolute and ambergris tincture are the pricey ones, buy 1 ml sizes.

Original inspired-by blend from the published notes."""

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    text = RECIPE.strip() + "\n"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
