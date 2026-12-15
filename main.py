"""Emit the 50g La Vie Est Belle-inspired perfume recipe."""

import os

# 50.0g batch: 10.0g fragrance oils (20%) + 40.0g perfumer's alcohol.
# Oil split is top 15% / heart 35% / base 50%, every weight >= 0.5g
# so a 0.1g kitchen scale can weigh it without big rounding error.
RECIPE = (
    "La Vie Est Belle-inspired perfume, 50.0g at 20% cosmetic fragrance oils "
    "(not food flavouring): sweet pear, powdery iris, praline-vanilla warmth. "
    "Top 15%: pear 1.0g, blackcurrant 0.5g. "
    "Heart 35%: iris 2.0g, jasmine 0.8g, orange blossom 0.7g. "
    "Base 50%: praline 2.2g, vanilla 1.4g, tonka bean 0.8g, patchouli 0.6g. "
    "Perfumer's alcohol 40.0g. Oils total 10.0g, all weighable on a 0.1g scale.\n"
    "1) Tare an amber glass spray bottle; add base, heart, then top oils, "
    "swirling each time. 2) Pour alcohol in slowly, cap, shake 30 seconds "
    "until clear. 3) Label the date; macerate 21 days dark and cool, shaking "
    "10 seconds daily in week 1, then twice weekly. 4) Test on paper; if "
    "alcohol bites, wait 7 more days.\n"
    "Patch-test on your inner elbow, wait 24 hours, and do not wear it if "
    "skin reddens or itches."
)


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    print(f"wrote {target} ({len(RECIPE)} chars)")


if __name__ == "__main__":
    write_entry()
