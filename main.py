"""Baccarat Rouge 540: Write the Home Recipe.

Writes the entry (an original inspired-by DIY recipe built from the
public notes of Baccarat Rouge 540) to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only. Deterministic: the same bytes on every run.

Drop counts assume the usual perfumery rule of thumb, about
20 drops per millilitre, so 60 drops make the 3.0 ml concentrate;
a pipette or 0.01 g scale gives the same result more precisely.
"""

import os

ENTRY = (
    "BR540 AT HOME \u2014 'RED GLASS' EXTRAIT, 12 ml at 25% "
    "(inspired-by, not the commercial formula).\n"
    "\n"
    "BUY: pre-diluted accords from a perfumery supplier, perfumer's "
    "alcohol 96%, amber spray bottle, pipettes.\n"
    "\n"
    "TINCTURE: crush 12 saffron threads, steep in 5 ml alcohol 7 days "
    "until deep gold; strain.\n"
    "\n"
    "CONCENTRATE (60 drops = 3.0 ml), base first: ambroxan 10% 12, "
    "cedarwood 6, fir balsam 10% 4, oakmoss 10% 2, ethyl maltol 10% "
    "(sugar cane) 6; heart: amberwood 12, ambergris tincture 3% 6; "
    "top: jasmine absolute 10% 6, saffron tincture 6. Swirl after "
    "each addition.\n"
    "\n"
    "DILUTE: add 9.0 ml alcohol = 12 ml at 25%. Cap, shake 30 s.\n"
    "\n"
    "MACERATE: 28 days, cool and dark, swirl twice weekly. Strip-test "
    "day 14 and 28; ready when the alcohol edge is gone and saffron "
    "reads hay-sweet over warm amberwood.\n"
    "\n"
    "WEAR/STORE: patch-test 24 h, then 1 spray per pulse point, never "
    "rub. Upright, cool, dark; use in 12 months. Alcohol is "
    "flammable \u2014 no flame.\n"
)


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
