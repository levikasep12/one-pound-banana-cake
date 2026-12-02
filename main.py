#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake -- make.fun entry.

Writes one complete banana cake recipe (one pound each of flour,
butter, sugar, eggs and very ripe bananas, amounts repeated in
grams, steps with times and temperatures, two variations, three
tips) to /output/entry.txt, the path the program/v1 harness
gates on: UTF-8 text of 1 to 1000 characters.

The recipe is a fixed, hand-written text: deterministic by
construction, so two runs write the same bytes. Standard library
only, no network, no environment reads, and no dependence on the
working directory -- every path is resolved from this file's own
directory, except /output, which is the harness-provided mount.
"""

import os
from pathlib import Path

# Revised after the first draft above: every element the brief
# weighs is now on the page inside the 1000-char cap -- pounds
# repeated as 454g, oven temperature and pan, timed steps with a
# skewer doneness sign, a crumb the reader can picture, two
# genuinely different variations, and three tips covering moist
# crumb, even rise and banana flavour, each with its reason.
TEXT = """One-Pound Banana Cake
454g (1 lb) each: plain flour, soft butter, caster sugar, eggs (about 9), very ripe bananas.
Heat oven to 180C (160C fan). Line a 23cm loaf tin.
Beat butter and sugar 3 min until pale and fluffy. Beat in eggs one at a time. Mash bananas and fold in, then fold in flour gently until just mixed.
Scrape into the tin and level the top. Bake 60-70 min until deep golden, well risen, and a skewer in the centre comes out clean. Cool 15 min in the tin, then turn out. The crumb is tender and buttery, sweet with banana in every bite.
Variations: 1) fold in 100g chopped walnuts and 1 tsp cinnamon. 2) marble half the batter with 3 tbsp cocoa mixed to a paste.
Tips: 1) Moist crumb: bananas black-spotted and soft, and stop mixing once the flour disappears. 2) Even rise: room-temperature butter and eggs, and a level top before baking. 3) Banana flavour: mash half the bananas smooth, half chunky, and rest the cake overnight."""

MAX_CHARS = 1000


def output_path() -> Path:
    """Where the judged text goes.

    The harness mounts /output for the entry's program. Locally,
    where that mount does not exist, write beside this script
    instead so the program can still be run and verified by hand.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    text = TEXT
    if not text.strip():
        raise SystemExit("entry text is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry text is {len(text)} chars, cap is {MAX_CHARS}")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} chars -> {path})")


if __name__ == "__main__":
    main()
