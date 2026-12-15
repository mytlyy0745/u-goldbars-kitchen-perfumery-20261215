"""Kitchen Perfumery entry: an original inspired-by La Vie Est Belle recipe.

Writes the recipe text to /output/entry.txt (falling back to ./entry.txt),
then prints the text and its character count against the 800 limit.
Standard library only.
"""

RECIPE_TEXT = """Kitchen Perfumery: Inspired-by La Vie Est Belle (original blend, 30 g)
Top: blackcurrant 0.6 g, pear 0.9 g. Heart: iris 0.8 g, jasmine 0.7 g, orange blossom 0.6 g. Base: praline accord 1.1 g, vanilla 0.9 g, patchouli 0.5 g, tonka bean 0.7 g. Perfumer's alcohol 23.2 g.
1. Weigh base oils on a 0.1 g kitchen scale into a clean 30 ml amber bottle; swirl 30 seconds.
2. Add heart oils, swirl again; then add top oils last so the fruity lift stays bright.
3. Pour in alcohol, cap tight, shake 1 minute until clear.
4. Macerate 14 days in a dark cupboard, shaking gently each day. Rest 2 more days, then decant to a 30 ml amber spray bottle. Fruity, powdery, then sweet-warm — best after week two.
Patch test: dab a little on inner wrist, wait 24 hours, and stop if redness or itching appears."""


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(RECIPE_TEXT)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(RECIPE_TEXT)
    print(RECIPE_TEXT)
    print(f"\n{len(RECIPE_TEXT)}/800 characters")


if __name__ == "__main__":
    main()
