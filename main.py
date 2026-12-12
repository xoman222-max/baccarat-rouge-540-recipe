#!/usr/bin/env python3
"""Baccarat Rouge 540 at Home: 10.00g, 20% EDP.

Writes one short DIY perfume recipe to /output/entry.txt, UTF-8,
1-1000 characters. Rebuilt 2026-12-12 after the Sauvage postmortem:
every material is weighed in grams to 0.01g (no drops), percentages
sum to 100%, the concentrate totals 2.00g, and 2.00g + 8.00g alcohol
makes exactly 10.00g at 20% EDP, stated in the title.
Checks: 6+18+22+12+12+14+8+6+2 = 100%; grams sum to 2.00g;
recipe is 999 characters. Lighter cut: 1.50g + 8.50g = 10.00g at 15%.
"""

import os

RECIPE = """Baccarat Rouge 540 at Home: 10.00g, 20% EDP

Weigh at 0.01g (Eden Botanicals/Perfumer's Apprentice), no drops.
TOP: saffron infusion 0.12g (6%), jasmine absolute 0.36g (18%)
HEART: amberwood 0.44g (22%), ambergris 10% in DPG 0.24g (12%)
BASE: fir balsam 0.24g (12%), Atlas cedarwood 0.28g (14%), sugar-cane accord 0.16g (8%), ambroxan 10% in DPG 0.12g (6%), oakmoss absolute 0.04g (2%)
Concentrate: 2.00g = 100%.

1. Dark vial: base, heart, top; swirl 30s each. Right when cedar-resin leads, jasmine glows behind, saffron hay dry on top.
2. Cap, macerate 4 weeks cool/dark, sniff weekly; ready when saffron softens, amberwood under jasmine, not shouting.
3. Add 8.00g perfumer's alcohol: 2.00+8.00=10.00g = 20% EDP. Rest 7 days, decant. Skin: salty-sweet in 10 min, woody-amber trail 6-8h.
4. Lighter: 1.50g concentrate + 8.50g alcohol = 10.00g at 15%.

Original public-notes blend. Patch-test 24h, never neat (oakmoss IFRA-limited); flammable: ventilate, no flame. Store cool/dark, from kids/pets.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
