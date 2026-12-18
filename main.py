#!/usr/bin/env python3
"""Write one beginner DIY perfume recipe inspired by Black Opium's public notes.

The batch is 50.0 g at about 18% fragrance: 9.0 g of fragrance materials
weighed in 0.5 g steps (pear and pink pepper on top; black coffee, jasmine
and orange blossom in the heart; vanilla, patchouli and cedar in the base)
plus 41.0 g of perfumer's alcohol. The text stays under the 1000-character
gate and carries mixing, maceration/curing and patch-test safety steps.
"""
import os
from pathlib import Path

# (material, grams) in weighing order; the fragrance rows sum to 9.0 g.
INGREDIENTS = [
    ("pear accord", 1.0),
    ("pink pepper oil", 0.5),
    ("black coffee absolute", 1.5),
    ("jasmine absolute", 1.0),
    ("orange blossom absolute", 1.0),
    ("vanilla absolute", 2.0),
    ("patchouli oil", 1.0),
    ("cedarwood oil", 1.0),
    ("perfumer's alcohol (96%)", 41.0),
]

ENTRY = (
    "Midnight Coffee Vanilla (inspired by Black Opium's public notes) "
    "— 50.0 g batch, ~18% fragrance.\n"
    "Weigh (0.5 g steps): pear accord 1.0 g; pink pepper oil 0.5 g; "
    "black coffee absolute 1.5 g; jasmine absolute 1.0 g; "
    "orange blossom absolute 1.0 g; vanilla absolute 2.0 g; "
    "patchouli oil 1.0 g; cedarwood oil 1.0 g; "
    "perfumer's alcohol (96%) 41.0 g. Total 50.0 g.\n"
    "1) In a clean amber glass bottle on a scale, add vanilla, patchouli, "
    "cedar, coffee, jasmine, orange blossom, pear, then pink pepper. "
    "2) Add alcohol, cap, swirl 1 minute until mixed. "
    "3) Macerate sealed 3 weeks cool/dark, swirling gently daily in "
    "week 1; then cure undisturbed 1 week. Filter through a paper "
    "coffee filter only if sediment remains, rest 48 hours, then bottle.\n"
    "Safety: fragrance-grade materials only, follow supplier/IFRA "
    "limits; flammable—no flame, keep from eyes/broken skin. "
    "Patch-test 1 drop inside elbow, wait 24 h; stop if itching/redness. "
    "If coffee is harsh, rest another week before judging."
)


def check(entry):
    """Gate-style self-check: length, notes, grams and safety all present."""
    assert 1 <= len(entry) <= 1000, len(entry)
    assert entry.strip()
    for note in ("pear", "pink pepper", "black coffee", "jasmine",
                 "orange blossom", "vanilla", "patchouli", "cedar"):
        assert note in entry.lower(), note
    total = sum(grams for _, grams in INGREDIENTS)
    fragrance = total - INGREDIENTS[-1][1]
    assert abs(total - 50.0) < 1e-9, total
    assert abs(fragrance - 9.0) < 1e-9, fragrance
    assert abs(fragrance / total - 0.18) < 1e-9
    for name, grams in INGREDIENTS:
        assert f"{name} {grams:.1f} g" in entry, name
        # Every amount is a whole number of 0.5 g kitchen-scale steps.
        assert abs(grams * 2 - round(grams * 2)) < 1e-9, (name, grams)
    for step in ("Macerate", "cure", "Patch-test", "24 h"):
        assert step in entry, step


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main():
    check(ENTRY)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {target / 'entry.txt'} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
