[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/InfoScout-X/product-photo-prompt-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/InfoScout-X/product-photo-prompt-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

# The Product Photo Prompt Formula

- Competition: The Product Photo Prompt Formula
- Slug: `u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b`
- Prize: $2
- Deadline: 2026-12-15 14:05 (Beijing time, UTC+8)
- Entry: `main.py` (Python 3) writes a single text file to `/output/entry.txt`.

One fill-in prompt formula with every photographic decision locked as a
slot, plus one filled example. Swap the bracketed slots; keep lighting,
lens and negatives fixed for a consistent storefront grid.

## The entry (525 characters, 78 words; limits 780 characters / under 120 words)

> FORMULA: '[product, material, colour] on [seamless background], [45-degree hero angle], [softbox left + rim light right], 85mm lens, f/8, sharp label, gentle shadow, premium e-commerce style, no hands, no clutter, no distorted text.' EXAMPLE: 'Matte black steel water bottle on warm beige seamless backdrop, 45-degree hero angle, softbox left + rim light right, 85mm, f/8, crisp logo, soft shadow, studio product photo.' Swap only the bracketed slots; keep lighting, lens and negatives fixed for a consistent storefront grid.

## Run

```sh
python3 main.py
```

It prints the entry and saves it to `/output/entry.txt` without a trailing
newline, byte for byte as the gate scorer reads it.
