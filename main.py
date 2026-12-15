"""Write the perfume recipe entry to /output/entry.txt."""

import os

ENTRY = (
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


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
