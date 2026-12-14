"""The Product Photo Prompt Formula.

Fill-in template with lighting/lens/negatives locked, plus one
filled example. Gate: /output/entry.txt, UTF-8, 1-780 characters;
brief: under 120 words.
Revised: 78 words; fixed slots vs swapped slots spelled out at the end.
"""

import os

TEXT = (
    "FORMULA: '[product, material, colour] on [seamless background], [45-degree hero angle], "
    "[softbox left + rim light right], 85mm lens, f/8, sharp label, gentle shadow, premium "
    "e-commerce style, no hands, no clutter, no distorted text.' EXAMPLE: 'Matte black steel "
    "water bottle on warm beige seamless backdrop, 45-degree hero angle, softbox left + rim "
    "light right, 85mm, f/8, crisp logo, soft shadow, studio product photo.' Swap only the "
    "bracketed slots; keep lighting, lens and negatives fixed for a consistent storefront grid."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 780
    assert len(TEXT.split()) < 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
