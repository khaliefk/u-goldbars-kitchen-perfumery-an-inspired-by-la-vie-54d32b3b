import os

ENTRY = (
    "La Vie Est Belle-inspired EDP, 30.0g total, 20% fragrance oils, "
    "all weights for a 0.1g kitchen scale. "
    "Top (15% of oils): pear 0.6g, blackcurrant 0.3g. "
    "Heart (32%): iris 1.0g, jasmine 0.5g, orange blossom 0.4g. "
    "Base (53%): praline 1.3g, vanilla 0.9g, patchouli 0.4g, tonka 0.6g. "
    "Perfumer's alcohol 24.0g. "
    "Tare a glass bottle; weigh base, heart, then top, stirring between layers. "
    "Pour in 12.0g alcohol slowly, cap and rest 24h, then add the last 12.0g "
    "and shake 10 seconds. "
    "Label the date; macerate dark and cool 14 days, shaking daily in week 1, "
    "then every 2-3 days. "
    "Too sweet at day 14? Stir in patchouli 0.2g + alcohol 2.0g and wait 3 more days. "
    "Patch-test inner elbow 24h before wearing; stop if red or itchy, "
    "check supplier skin limits, and keep from eyes and flame."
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
