import os

MAX_CHARS = 800

INTRO = "Parisian Picnic — a 10ml rollerball in Coco Mademoiselle's spirit, built upside-down so the citrus stays bright."
SUPPLIES = "You need: 10ml roller bottle, 8.5ml jojoba oil, essential/fragrance oils below."
FINISH_STEP = "4. Fill with jojoba (about 15% scent), cap, roll between palms 1 minute. Rest overnight; wearable same day, rounder after 2 days."
CLOSING = "Bright orange-bergamot opens, rose-jasmine glows, then vanilla-musk lingers. Too floral? Next batch swap 1 rose drop for orange. Patch-test first, keep off broken skin, avoid strong sun where applied."

# Single source of truth for the formula: (step, label, [(drops, ingredient)], suffix).
# Built base-first so the volatile citrus top notes go in last and stay bright.
LAYERS = [
    (1, "Base first", [(2, "drops patchouli"), (1, "vetiver"), (3, "vanilla"),
                       (3, "white musk fragrance oil")], "."),
    (2, "Heart", [(5, "May rose"), (4, "jasmine"),
                  (2, "lychee fragrance oil")],
     " — lychee is the juicy bridge from fruit to flowers."),
    (3, "Top last", [(5, "Sicilian orange"), (4, "FCF bergamot")], "."),
]
EXPECTED_TOTAL_DROPS = 29


def render_layer(step, label, ingredients, suffix):
    drops = ", ".join(f"{count} {name}" for count, name in ingredients)
    return f"{step}. {label}: {drops}{suffix}"


def layer_steps():
    total = sum(count for _, _, ingredients, _ in LAYERS for count, _ in ingredients)
    if total != EXPECTED_TOTAL_DROPS or any(
        count <= 0 for _, _, ingredients, _ in LAYERS for count, _ in ingredients
    ):
        raise ValueError(f"formula totals {total} drops, expected {EXPECTED_TOTAL_DROPS}")
    return [render_layer(*layer) for layer in LAYERS]


SECTIONS = [INTRO, SUPPLIES, *layer_steps(), FINISH_STEP, CLOSING]


def build_entry():
    entry = "\n".join(SECTIONS) + "\n"
    if len(entry) > MAX_CHARS:
        raise ValueError(f"recipe is {len(entry)} chars, limit is {MAX_CHARS}")
    return entry


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_entry())

if __name__ == "__main__":
    main()
