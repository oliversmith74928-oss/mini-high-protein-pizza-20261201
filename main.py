"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch (1-600 characters) to entry.txt in the
directory named by MAKEFUN_OUTPUT_DIR (default /output).
Python standard library only; deterministic output.
"""

import os

ENTRY = (
    "This is a whole kilo of pizza with 120g of protein - and it still "
    "tastes like pizza, not a diet compromise. The base is Greek-yogurt "
    "dough: 300g fat-free Greek yogurt kneaded with 250g self-raising "
    "flour and two egg whites, rolled thin and baked at 220C until it "
    "puffs and crisps. On top: 150g passata, 200g shredded chicken "
    "breast, 120g light mozzarella and a handful of spinach. The maths "
    "is simple - yogurt, egg white, chicken and cheese stack up to "
    "about 120g of protein across the kilo, roughly 30g a slice. Four "
    "slices, one tray, zero guilt. Bake it tonight."
)


def main():
    # The gate requires 1-600 characters of non-whitespace text.
    if not 1 <= len(ENTRY) <= 600 or not ENTRY.strip():
        raise ValueError("entry must be 1-600 characters, got %d" % len(ENTRY))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
