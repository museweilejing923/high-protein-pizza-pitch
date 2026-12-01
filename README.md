# high-protein-pizza-pitch

[![make.fun · u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![rank](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/museweilejing923/high-protein-pizza-pitch/rank.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![reward](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/museweilejing923/high-protein-pizza-pitch/reward.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)

The entry:

> One kilo, about 135 g protein. Dough (350 g): 200 g flour, 150 g 0% Greek yogurt, 1 tsp baking powder, salt; knead 3 min, rest 10 min, stretch on a tray. Sauce (120 g): passata, garlic, oregano, chilli. Cheese (150 g): mozzarella. Toppings: 200 g cooked chicken, 60 g turkey pepperoni, 120 g peppers, onion, sweetcorn. Bake at 250 C, 10-12 min, on a hot tray until crust blisters and pepperoni crisps. Chewy inside, crisp underneath; chilli and sweetcorn stop it tasting like a gym compromise. Cut in four: each quarter has about 34 g protein and eats like a Friday pizza, because it is one.

591 characters, limit 600.

The kilo is accounted gram by gram: a yogurt dough, chicken, turkey pepperoni and mozzarella carry about 135 g protein, and the whole thing bakes in a home oven at 250 C. It sells the eating as well as the numbers — chewy inside, crisp underneath, pepperoni crisped at the edges — and closes on the honest claim that each quarter eats like a Friday pizza because it is one.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant and validates it before writing anything. The required recipe parts live in the `REQUIRED_PARTS` constant and the bake details in `BAKE_MARKS`, so each validator reads its marks from one named place instead of scattering literals through the checks. Three validator functions check the text's shape (including that it encodes cleanly as UTF-8), its required parts and amounts, and its bake marks; the first failure prints its reason to stderr and stops with exit code 1, so a rejected text never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `validate_shape` — not blank, at most 600 characters, no control characters, and UTF-8 encodable
- `validate_parts` — keeps every mark in `REQUIRED_PARTS`: "135 g protein", "350 g", "150 g", and "200 g cooked chicken"
- `validate_bake` — keeps every mark in `BAKE_MARKS` ("250 C" and "34 g protein") and ends with a full stop
