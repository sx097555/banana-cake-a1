#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — make.fun entry.

Writes the complete classic banana cake recipe (one pound each of flour,
butter, sugar, eggs and very ripe bananas) to /output/entry.txt.
"""

import os

RECIPE = """One-Pound Banana Cake

Cream 1 lb (454 g) soft butter with 1 lb (454 g) sugar for 4 minutes until pale and fluffy. Mash 1 lb (454 g) very ripe bananas — skins nearly black — with a fork, leaving small lumps. Beat in 1 lb (454 g) eggs (about 9) and 2 tsp vanilla. Fold in 1 lb (454 g) self-raising flour with 1 tsp baking soda and a pinch of salt, in two goes, just until no streaks remain. Spoon into a greased, lined 9-inch round tin. Bake at 350°F (175°C) for 55–65 minutes, until a skewer comes out clean and the top springs back. Cool 15 minutes, then turn out. The crumb is golden, tender, and smells of caramelised banana.

Variations: swirl in dark chocolate chunks and peanut butter; or fold in toasted walnuts under a cinnamon streusel.

Tips: (1) Use bananas so ripe they smell of toffee — under-ripe fruit gives no flavour. (2) Stop mixing once the flour disappears, or the cake turns tough. (3) If the top browns early, tent it with foil and keep baking until the centre is set."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote /output/entry.txt ({len(RECIPE)} characters)")

if __name__ == "__main__":
    main()
