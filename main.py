"""Kitchen perfumery: inspired-by Black Opium recipe, <=1000 characters.

One 30 g bottle at 15% fragrance: every ingredient weighed in grams
on a 0.1 g scale, grouped top / heart / base around the publicly
known notes -- pear and pink pepper over jasmine, orange blossom
and black coffee, on vanilla, patchouli and cedar.
"""

import os

# (material, grams). Coffee and vanilla lead, as in the original;
# the white flowers carry the middle, pear/pink pepper only sparkle.
TOP = [("pear accord", 0.4), ("pink pepper oil", 0.2)]
HEART = [
    ("black coffee absolute", 0.9),
    ("jasmine absolute", 0.6),
    ("orange blossom absolute", 0.5),
]
BASE = [
    ("vanilla oleoresin", 0.9),
    ("cedarwood oil", 0.6),
    ("patchouli oil", 0.4),
]
ALCOHOL_GRAMS = 25.5  # perfumer's alcohol, 190 proof


def group(name, items):
    parts = ", ".join(f"{note} {grams:.1f} g" for note, grams in items)
    return f"{name}: {parts}."


def render():
    lines = [
        "Inspired by Black Opium (original blend, not its formula): "
        "one 30 g bottle, 15% fragrance. Weigh on a 0.1 g scale.",
        group("Top", TOP),
        group("Heart", HEART),
        group("Base", BASE),
        f"Perfumer's alcohol (190 proof) {ALCOHOL_GRAMS:.1f} g.",
        "Mix: put base, then heart, then top in a clean 30 ml glass "
        "spray bottle. Add half the alcohol, cap, shake 1 minute until "
        "the coffee and vanilla dissolve, then add the rest and shake again.",
        "Macerate: label with the date, rest 3 weeks in a dark, cool "
        "cupboard, shaking gently each day for the first week, then cure "
        "3 days undisturbed. Decant clear perfume off any sediment.",
        "Patch test: spray once on the inner elbow, wait 24 hours, and "
        "do not wear it if skin reddens or itches. Flammable: keep from "
        "flame and eyes; use 2 sprays, wrists and neck.",
    ]
    return "\n".join(lines)


def main():
    fragrance = sum(grams for _, grams in TOP + HEART + BASE)
    assert abs(fragrance - 4.5) < 1e-9, fragrance
    assert abs(fragrance + ALCOHOL_GRAMS - 30.0) < 1e-9
    text = render()
    for note in ("pear", "pink pepper", "black coffee", "jasmine",
                 "orange blossom", "vanilla", "patchouli", "cedar"):
        assert note in text, note
    assert text.count(" g") >= 9  # every ingredient weighed in grams
    assert "Macerate" in text and "Patch test" in text
    assert 1 <= len(text) <= 1000, len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(len(text), "characters")
    print(text)


if __name__ == "__main__":
    main()
