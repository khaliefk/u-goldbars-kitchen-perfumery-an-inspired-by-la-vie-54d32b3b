#!/usr/bin/env python3
"""Write an inspired-by La Vie Est Belle DIY perfume recipe to entry.txt.

Original blend built only from the fragrance's public notes. Amounts are
data, not prose: the totals printed in the entry are computed from the
ingredient table, so the recipe always adds up.
"""

import os

# (note, grams) per layer; every amount is a weighable 0.10g step.
LAYERS = [
    ("Top", [("pear", 0.60), ("blackcurrant", 0.40)]),
    ("Heart", [("iris", 0.90), ("jasmine", 0.50), ("orange blossom", 0.40)]),
    ("Base", [("praline", 1.20), ("vanilla", 0.90),
              ("patchouli", 0.50), ("tonka bean", 0.60)]),
]
ALCOHOL_G = 24.00


def build_entry() -> str:
    oils_g = sum(g for _, items in LAYERS for _, g in items)
    total_g = oils_g + ALCOHOL_G
    lines = [
        "Inspired-by La Vie Est Belle: 30g Eau de Parfum "
        "(original, from public notes only)",
        "Weigh these fragrance oils (not undiluted absolutes) on a kitchen "
        "scale reading to 0.1g, into a glass beaker:",
    ]
    for layer, items in LAYERS:
        lines.append(
            f"{layer}: " + ", ".join(f"{name} {g:.2f}g" for name, g in items)
        )
    lines += [
        f"Oils {oils_g:.2f}g + {ALCOHOL_G:.2f}g perfumer's alcohol "
        f"= {total_g:.2f}g total (20% strength).",
        "Mix base first, then heart, then top; swirl 1 minute, add alcohol, "
        "swirl again, funnel into a 30ml dark glass spray bottle, "
        "label/date it.",
        "Macerate 14 days in a cool dark cupboard, shaking gently daily, "
        "then rest 48 hours and test on a paper strip.",
        "Patch test: dab inside your elbow, wait 24 hours; skip if "
        "redness or itching appears; keep off broken skin/eyes.",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    entry = build_entry()
    assert 1 <= len(entry) <= 800, len(entry)
    assert entry.strip()
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(entry)
    except OSError:
        out = os.path.join("output", "entry.txt")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(entry)
    print(f"wrote {out} ({len(entry)} chars)")


if __name__ == "__main__":
    main()
