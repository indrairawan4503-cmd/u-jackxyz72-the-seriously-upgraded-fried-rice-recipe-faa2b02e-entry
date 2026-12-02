#!/usr/bin/env python3
"""Kimchi-Gochujang Fried Rice (variant C) — make.fun bounty entry.

Writes the recipe to /output/entry.txt first, then (guarded) copies it to
the repo root as entry.txt so a read-only repo never crashes the run.
"""

import os
import shutil

ENTRY = """Kimchi-Gochujang Fried Rice: smoky, tangy, sesame-crackled.

Sauce: 2 tbsp gochujang, 1 tbsp soy sauce, 1 tsp sesame oil, 1 tsp sugar, 1 tsp rice vinegar, 1 tbsp kimchi brine. Protein: 150g diced Spam. Vegetables: 150g chopped kimchi, 3 spring onions, 1 carrot. Egg: 2 eggs, 1 jammy (6.5-min boil). Aromatics: 3 garlic cloves, 1 tbsp ginger, 1 tsp toasted sesame, 6 perilla leaves.

Cook: Heat wok high 2 min till smoking. Fry Spam 2 min till crisp. Add garlic, ginger, 30 sec. Stir in kimchi 1 min. Add 400g day-old rice, press flat, sear 2 min untouched, toss, sear 1 min. Pour sauce at edges, toss 1 min on high. Push aside, scramble 1 egg 1 min, fold in. Top with jammy egg, sesame, perilla.

Variations: 1) Swap Spam for mushrooms + extra kimchi, veggie. 2) Add chilli crisp and a fried egg for breakfast rice.

Tips: 1) Cold day-old rice keeps grains separate. 2) Sear undisturbed on max heat for smoky wok hei. 3) Sauce down the wok sides, never on the rice, so grains stay never soggy."""


def main():
    text = ENTRY.strip() + "\n"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Verify what we wrote: non-empty, within the 1-1000 char gate.
    written = open("/output/entry.txt", encoding="utf-8").read()
    assert 1 <= len(written.strip()) <= 1000, "entry out of gate: %d chars" % len(written.strip())
    print("wrote /output/entry.txt: %d chars" % len(written.strip()))
    try:
        root = os.path.dirname(os.path.abspath(__file__))
        shutil.copyfile("/output/entry.txt", os.path.join(root, "entry.txt"))
    except Exception:
        pass


if __name__ == "__main__":
    main()
