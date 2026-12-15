# SPDX-License-Identifier: MIT
"""Kitchen Perfumery: inspired-by La Vie Est Belle recipe (100g)."""
import os

ENTRY = """La Vie Est Belle, Kitchen Style — 100g
Original inspired-by sweet iris-gourmand, not the proprietary formula.
Top: blackcurrant bud absolute 1g, pear fragrance oil 2g.
Heart: orris (iris) butter 10% 2g, jasmine absolute 2.5g, neroli (orange blossom) 1.5g.
Base: praline fragrance oil 4g, vanilla oleoresin 3g, patchouli oil 2g, tonka absolute 2g.
Plus perfumer's alcohol 80g. Oils total 20g; blend 100g (grams = percent).
1) Weigh all on a 0.1g scale into a clean glass jar.
2) Stir base, then heart, then top oils into the alcohol.
3) Cap, shake 1 minute, label with date.
4) Macerate 14 days dark and cool; shake daily the first week.
5) Rest 2 days, coffee-filter into a spray bottle.
Safety: patch-test inner elbow, wait 24 hours before wearing; keep from eyes, flames, children."""

# Gram check: top 3 + heart 6 + base 11 = 20g oils; +80g alcohol = 100g.
assert 1 + 2 + 2 + 2.5 + 1.5 + 4 + 3 + 2 + 2 == 20
assert 20 + 80 == 100
assert 1 <= len(ENTRY) <= 800, len(ENTRY)

def write_entry():
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {out}: {len(ENTRY)} chars, {len(ENTRY.encode('utf-8'))} bytes")

if __name__ == "__main__":
    write_entry()
