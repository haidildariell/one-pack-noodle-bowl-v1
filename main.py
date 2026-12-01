"""One Pack, One Seriously Upgraded Bowl.

Writes a single upgraded instant-noodle recipe to /output/entry.txt.
Deterministic: no randomness, no time, no network, no file reads.
"""

import os


def build_recipe():
    """Assemble the recipe from named sections, in serving order."""
    sections = [
        "Sesame Dan Dan Upgrade - one pack chicken instant noodles.",
        "Broth boost: 400ml water, the seasoning sachet, 1 tbsp tahini, "
        "1 tsp chilli oil, 1 tsp black vinegar, 1 tsp soy sauce.",
        "Cook: boil the noodles 2 min on high heat. Add 80g minced pork "
        "and 1 bok choy, halved; simmer 2 min on medium. Stir in the "
        "broth mix and cook 1 min more.",
        "Egg: soft-boil 6.5 min, cool, halve.",
        "Serve: noodles in a bowl, ladle over the broth, top with the "
        "egg, 1 tbsp crushed peanuts, 2 sliced spring onions and a "
        "final drizzle of chilli oil.",
        "Variations: veggie - swap pork for 80g mushrooms and add an "
        "extra 1 tsp tahini; bright - swap the vinegar for lime juice "
        "and add chopped coriander.",
        "Tips: cook the noodles 30 sec short, they finish in the hot "
        "broth; bloom the chilli oil into the tahini first so it never "
        "splits; eat at once, the broth thickens as it cools and the "
        "chilli oil blooms red across the sesame-gold broth.",
    ]
    return "\n".join(sections)


def validate_recipe(text):
    """Enforce the bounty gate: UTF-8 text, 1-1000 chars, not only whitespace."""
    if not text.strip():
        raise ValueError("recipe is empty or only whitespace")
    if len(text) > 1000:
        raise ValueError("recipe exceeds 1000 chars: %d" % len(text))
    text.encode("utf-8")
    return text


RECIPE = build_recipe()


def main():
    text = validate_recipe(RECIPE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        probe = open(out_path, "w", encoding="utf-8")
        probe.close()
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
