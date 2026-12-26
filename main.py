#!/usr/bin/env python3
"""Write one short original DIY perfume recipe inspired by the notes of
Black Opium to /output/entry.txt (gate: UTF-8 text, 1-1000 characters).

The recipe is a 10 g small batch: bitter black coffee leads against
vanilla so the blend reads as a deep gourmand, never a cafe drink.
All eight public notes are weighed in grams; mixing steps, a 4-week
maceration plus 1-week cure, and a 24-hour patch test are included.
"""
import os

RECIPE = (
    "Dark Roast Vanilla \u2014 10 g batch. Dissolve 1.8 g black coffee absolute "
    "and 1.1 g vanilla absolute in 4.1 g perfumer's alcohol, then add 0.4 g "
    "jasmine, 0.5 g orange blossom, 0.5 g pear, 0.3 g pink pepper, 0.4 g "
    "patchouli and 0.9 g cedar. Seal in amber glass, macerate 4 weeks in the "
    "dark, shaking once a week, chill-filter, then cure 1 week before use. "
    "Patch-test one drop on the inner wrist for 24 hours first. The coffee "
    "stays dark and bitter against the vanilla, so the blend lands as a deep "
    "gourmand, not a sweet cafe drink."
)


def main():
    # Gate check: the entry must be 1-1000 characters of non-blank text.
    assert 1 <= len(RECIPE) <= 1000 and RECIPE.strip(), "entry out of gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote /output/entry.txt ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
