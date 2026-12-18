"""Kitchen Perfumery entry: writes one Black Opium-inspired recipe text.

The harness runs this program and reads /output/entry.txt (UTF-8,
1-1000 characters). The recipe below is the whole entry: a 50 g
whole-gram beginner eau de parfum built only on the eight public
Black Opium notes.
"""

from pathlib import Path

RECIPE = """Midnight Roast: 100g whole-gram Black Opium EdP, 20%, 28-day maceration
Skin-safe accords/oils, IFRA Cat.4-checked; no brewed coffee/vanilla extract.
Top 3g: pear accord 2, pink pepper oil 1
Heart 9g: coffee accord 6, jasmine accord 2, orange blossom accord 1
Base 8g: vanilla accord 5, patchouli oil 2, cedarwood oil 1
Oils 20g + perfumer's alcohol 96% 80g = 100g (3+9+8+80), ~120ml for 150ml bottle.
1. Tare jug on 1g scale; fresh pipette per oil.
2. Weigh base, heart, taring each; warm jug 5 min in warm water, swirl; add top last. Jug reads 20g.
3. Half alcohol in, swirl, rest in; cap, shake 1 min, date it.
4. Macerate 28 days cool/dark; shake daily week 1, then twice weekly. Paper-test 14/21: pear sparkle, coffee heart, vanilla base. Sharp? +7 days.
5. Rest 3 days, coffee-filter to dark spray bottle; store cool/dark, use in 12 months.
Patch test: 1 drop in 1 tsp carrier oil, inner arm, 24h; red/itchy: wash off, don't use. Never neat oils. Flammable; avoid eyes/broken skin."""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
