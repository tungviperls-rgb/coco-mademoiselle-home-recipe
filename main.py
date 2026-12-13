"""Print a beginner perfume recipe inspired by Coco Mademoiselle's notes."""

from pathlib import Path

ENTRY = """Porcelain Orange - inspired-by, not Chanel's formula (10 ml, 20% parfum)
Buy 2-5ml vials (Perfumer's Apprentice/Eden Botanicals/Etsy): sweet orange, bergamot FCF, rose absolute, jasmine sambac, lychee oil, patchouli, vetiver, vanilla oleoresin, white-musk oil, perfumer's alcohol (or 190-proof Everclear), pipettes, 10ml atomiser.
Drops (1 drop ~0.05ml; 40 drops = 2.0ml oils + 8.0ml alcohol):
Base first: patchouli 4, vetiver 2, vanilla 6, white musk 6.
Heart next: rose 4, jasmine 3, lychee 3.
Top last: sweet orange 7, bergamot FCF 5.
Method: add in that order, swirl between layers, top with alcohol, cap, shake, date-label. Macerate 14 days cool/dark, shake daily week 1, rest 2 days; citrus softens, rose/musk bloom.
Wear: 2 sprays neck/wrists, don't rub: bright citrus 30 min, rosy lychee heart, warm patchouli-vanilla-musk 6-8 hours.
Safety: patch-test inside elbow 24h, stop if irritated; obey supplier skin limits, keep from flame/eyes, never ingest."""

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
