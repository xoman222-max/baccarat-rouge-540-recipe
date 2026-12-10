#!/usr/bin/env python3
"""Baccarat Rouge 540 at Home: One DIY Recipe.

Writes a single short DIY perfume recipe (inspired by Baccarat Rouge 540's
public notes) to /output/entry.txt, UTF-8, 1-1000 characters.
100-drop concentrate, 4-week maceration, dilution to a ~20% EDP.
Verified: the recipe is 997 characters / 998 bytes, drops sum to 100.
Drop total check: 6+18+22+12+12+14+8+6+2 = 100 drops.
"""

import os

RECIPE = """Baccarat Rouge 540 at Home - inspired-by EDP, 100-drop concentrate

TOP: saffron infusion 6 (hay), jasmine 18 (floral)
HEART: amberwood 22 (mineral wood), ambergris 10% 12 (salty skin)
BASE: fir balsam 12 (resinous), cedarwood 14 (pencil shavings), sugar cane 8 (caramel), ambroxan 10% 6 (amber lift), oakmoss 2 (fixative, IFRA-limited)

SOURCE: Perfumer's Apprentice, Eden Botanicals - absolutes neat, ambroxan/ambergris 10%.

METHOD
1. Blend top to base, swirling after each: saffron-gold, woody-amber, sweet-resinous.
2. Cap, macerate 4 weeks cool and dark; sniff weekly - done when saffron softens, amberwood under jasmine.
3. Add 40 ml perfumer's alcohol (190°) for ~20% EDP; rest 7 days, decant to sprayer.
4. Summer: 30 ml alcohol + 10 ml distilled water, oakmoss 1 drop.

WEAR
Spray once per wrist and at the neck; wait 10 min for the amber to bloom. Store dark glass, cool and dark, away from kids and pets. Patch-test, wait 24 h; never wear neat. Alcohol flammable: no flame, ventilate.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
