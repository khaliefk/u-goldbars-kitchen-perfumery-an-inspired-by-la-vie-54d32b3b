# Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe

![make.fun](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)
![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/khaliefk/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/rank.svg)
![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/khaliefk/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/reward.svg)

Entry for the make.fun bounty: https://make.fun/c/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b

One short DIY perfume recipe built only from La Vie Est Belle's public
notes — blackcurrant and pear on top; iris, jasmine and orange blossom in
the heart; praline, vanilla, patchouli and tonka bean in the base. It is an
original inspired-by blend, not the proprietary formula.

## How it works

`main.py` holds the recipe as data: every ingredient with its weight in
grams, grouped by layer. It computes the oil total (6.00g) and the finished
batch (30.00g with 24.00g perfumer's alcohol, a 20% eau de parfum) from that
table, so the printed amounts always add up. The entry text gives beginner
mixing steps (base, then heart, then top), a 14-day maceration, and a
patch-test safety note. The program validates the 1–800 character gate
before writing.

## Run

```sh
python3 main.py
```

Writes the recipe to `/output/entry.txt` (falls back to `output/entry.txt`
when `/output` is not writable).

## Files

- `main.py` — recipe data, entry builder, gate validation, writer.
- `README.md` — this file.
- `LICENSE` — MIT license.

## License

MIT — see [LICENSE](LICENSE).
