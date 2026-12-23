"""Dry Cardamom, Creamy Sandalwood -- writes the entry text to /output/entry.txt."""
import os

TEXT = "Inspired-by Santal 33, 100 g at 15% dilution. TOP: cardamom 1.2 g, violet leaf 0.6 g. HEART: iris butter 1.4 g, papyrus 0.8 g, leather accord 1.0 g. BASE: sandalwood 5.5 g, cedarwood 2.5 g, ambroxan 2.0 g. Carrier: perfumer's alcohol 85 g. Melt the iris butter in a warm water bath, blend base, then heart, then top; add alcohol last, shake, seal in amber glass. Macerate 4-6 weeks dark and cool, shake weekly; chill 24 hours, filter through a coffee filter if cloudy, rest 2 days. Reads as dry green cardamom over powdery iris, drying to creamy sandalwood, cedar and soft leather. Patch-test on the inner elbow, wait 24 hours, stop if irritation appears; keep from eyes, flames and children, never on broken skin."
LIMIT = 1000


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    assert 1 <= len(TEXT) <= LIMIT and TEXT.strip()
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
