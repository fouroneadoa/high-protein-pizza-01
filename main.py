"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch (575 characters, inside the 1-600 gate) for the
1 kg high-protein pizza to entry.txt in the grader output directory.

The pitch names every ingredient with grams and protein, and the numbers
add up on the page: dough 32 + 20 + 6 = 58g, topping 1 + 44 + 62 = 107g,
58 + 107 = 165g of protein in exactly 250 + 200 + 50 + 100 + 200 + 200
= 1,000g of pizza. Stdlib only.

The grader mounts the output directory and sets only MAKEFUN_OUTPUT_DIR,
so write there first and fall back to OUT_DIR. The output directory is
never deleted or recreated.
"""

import os

PITCH = (
    "Bake a kilo of pizza tonight that eats like a treat and counts like "
    "a plan: 165g of protein in exactly 1,000g. Start with a crust that "
    "pulls its weight \u2014 250g bread flour (32g), 200g Greek yogurt "
    "(20g) and one egg (6g) \u2014 kneaded soft, rolled thin, baked golden. "
    "Ladle on 100g tomato sauce (1g), scatter 200g part-skim mozzarella "
    "(44g) and 200g sliced chicken breast (62g), then 220\u00b0C for 18 "
    "minutes till the cheese bubbles and the chicken crisps. Dough 58g + "
    "topping 107g = 165g. Shop-bought, one tray: a quarter is about 41g "
    "of protein, and it still tastes like pizza night."
)

MIN_CHARS = 1
MAX_CHARS = 600


def _output_dir():
    """Grader output dir: MAKEFUN_OUTPUT_DIR first, OUT_DIR as fallback."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    raise SystemExit("neither MAKEFUN_OUTPUT_DIR nor OUT_DIR is set")


def _check_numbers():
    """The self-adding sums printed in the pitch, verified in code."""
    dough = 32 + 20 + 6
    topping = 1 + 44 + 62
    weight = 250 + 200 + 50 + 100 + 200 + 200
    if dough != 58 or topping != 107:
        raise SystemExit("protein sums do not match the pitch")
    if dough + topping != 165 or weight != 1000:
        raise SystemExit("totals do not match the pitch")


def main():
    _check_numbers()
    chars = len(PITCH)
    if not MIN_CHARS <= chars <= MAX_CHARS:
        raise SystemExit(f"pitch is {chars} chars, gate needs 1-600")
    if not PITCH.strip():
        raise SystemExit("pitch is only whitespace")
    out = _output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(PITCH)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != PITCH.encode("utf-8"):
        raise SystemExit("entry.txt on disk does not match the pitch")
    print(f"wrote {path} ({chars} chars, verified)")


if __name__ == "__main__":
    main()
