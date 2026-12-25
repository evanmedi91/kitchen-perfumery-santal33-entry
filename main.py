# SPDX-License-Identifier: MIT
"""Dry Cardamom, Creamy Sandalwood - a Santal 33-inspired kitchen perfumery formula.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt when that
environment variable is set, otherwise to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = """\
Dry Cardamom, Creamy Sandalwood
A Santal 33-inspired kitchen perfumery formula (original interpretation, not a copy)

Dry spice up top, a soft violet-iris heart, and a long creamy sandalwood
base with a suede-leather edge. All amounts below are grams of neat
perfumery material for a 20.00 g concentrate batch. Weigh on a 0.01 g
scale, add materials from heaviest to lightest, and stir gently between
additions.

TOP NOTES - 2.00 g
- Cardamom oil                    0.90 g   dry, green spice; the signature opening
- Bergamot oil, FCF               0.60 g   brief citrus lift
- Pink pepper CO2 extract         0.30 g   sparkling dry heat
- Violet leaf accord              0.20 g   green, watery leaf

HEART NOTES - 5.00 g
- Methyl ionone gamma             1.50 g   powdery violet-iris body
- Hedione (methyl dihydrojasmonate) 1.40 g  airy floral diffusion
- Suede leather accord            0.80 g   soft, worn-leather warmth
- Orris / iris accord             0.70 g   cool powder, keeps it dry
- Cypriol (nagarmotha) oil        0.60 g   papyrus-like dry wood

BASE NOTES - 13.00 g
- Sandalwood oil (Santalum album) 3.20 g   creamy natural sandalwood
- Sandalwood accord (santalol-type) 2.30 g boosts creaminess and tenacity
- Iso E Super                     2.20 g   velvety woody volume
- Cedarwood Atlas oil             1.80 g   dry pencil-cedar structure
- Ethylene brassylate             1.70 g   clean creamy musk
- Ambroxan                        1.00 g   warm ambergris-like radiance
- Labdanum resinoid               0.40 g   amber depth
- Benzoin resinoid                0.40 g   soft balsamic sweetness

Total concentrate: 20.00 g

DILUTION - 15% (eau de parfum strength)
- Concentrate                     15.00 g  (reserve the remaining 5.00 g)
- Perfumer's alcohol              85.00 g  (96% ethanol, perfumery grade)
Total finished perfume: 100.00 g at 15% fragrance concentration.
For a small test, scale down proportionally, e.g. 1.50 g concentrate
plus 8.50 g alcohol for a 10.00 g sample.

METHOD
1. Weigh the base notes into a clean amber glass bottle, then the heart
   notes, then the top notes. Cap and swirl until fully dissolved;
   warm the closed bottle briefly in lukewarm water if resins are slow.
2. Rest the concentrate 7-14 days in a cool, dark place (first
   maceration), swirling gently every few days.
3. Dilute to 15% with perfumer's alcohol as above, cap tightly, and
   macerate 3-4 weeks in a cool, dark place. Shake gently once a day
   for the first week, then leave undisturbed.
4. Chill the bottle for 24 hours and filter through a coffee filter if
   any haze or sediment appears. Bottle, label with name and date, and
   let it settle a few more days before judging the final scent.

EXPECTED WEAR
A dry cardamom and violet-leaf opening, a powdery iris and suede heart,
and a creamy sandalwood, cedar, and musk drydown that sits close to the
skin for 6-10 hours on most wearers.

SAFETY AND PATCH TEST
- Patch test first: apply a small amount of the finished 15% perfume to
  the inner elbow or behind the ear and wait 24-48 hours. Do not use if
  redness, itching, or burning occurs.
- For external use only. Avoid eyes, mucous membranes, and broken or
  freshly shaved skin. Do not ingest.
- Flammable: keep away from flame and heat; store cool, dark, and out of
  reach of children and pets.
- Check each supplier's SDS and current IFRA limits for your materials
  (especially cardamom, violet leaf, cypriol, and labdanum) and adjust
  if your grades require lower levels. This is a home perfumery recipe,
  not a certified commercial formula.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {output_path}")


if __name__ == "__main__":
    main()

# Revise kitchen perfumery entry
