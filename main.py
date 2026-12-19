"""Write the Kitchen Perfumery entry text to /output/entry.txt."""

import os

ENTRY = """Midnight Counter Espresso Bloom - inspired-by, 30.0 g batch (~18% concentrate)
Weigh on a 0.1 g scale into a clean amber spray bottle:
Base: vanilla absolute 1.5 g, patchouli essential oil 0.4 g, cedarwood essential oil 0.4 g.
Heart: coffee absolute 1.2 g, jasmine absolute 0.6 g, orange blossom absolute 0.5 g.
Top: pear accord/fragrance oil 0.6 g, pink pepper essential oil 0.2 g.
Add perfumer's alcohol 24.6 g last. Total 30.0 g.
Steps: 1) Tare bottle; add base, heart, then top; swirl 30 seconds. 2) Add alcohol slowly, cap, shake gently 1 minute. Label name/date; flammable, keep from flame, eyes, children; never ingest.
Macerate 3-4 weeks cool and dark, shaking daily in week 1, then twice weekly. Rest 2 days, filter through an unbleached coffee filter into the spray bottle, cure 1 more week.
Patch test: one spray on inner forearm, wait 24 h before wearing; do not wear if redness/itching occurs. If coffee bites, next batch swap 0.2 g coffee for 0.2 g vanilla.
"""


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
