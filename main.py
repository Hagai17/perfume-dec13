import os

ENTRY = """Parisian Picnic — a 10ml rollerball in Coco Mademoiselle's spirit, built upside-down so the citrus stays bright.
You need: 10ml roller bottle, 8.5ml jojoba oil, essential/fragrance oils below.
1. Base first: 2 drops patchouli, 1 vetiver, 3 vanilla, 3 white musk fragrance oil.
2. Heart: 5 May rose, 4 jasmine, 2 lychee fragrance oil — lychee is the juicy bridge from fruit to flowers.
3. Top last: 5 Sicilian orange, 4 FCF bergamot.
4. Fill with jojoba (about 15% scent), cap, roll between palms 1 minute. Rest overnight; wearable same day, rounder after 2 days.
Bright orange-bergamot opens, rose-jasmine glows, then vanilla-musk lingers. Too floral? Next batch swap 1 rose drop for orange. Patch-test first, keep off broken skin, avoid strong sun where applied.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
