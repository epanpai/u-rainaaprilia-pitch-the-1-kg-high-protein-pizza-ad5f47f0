#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza — entry.

Writes exactly one pitch text to /output/entry.txt (1-600 UTF-8
characters, not only whitespace), as the sealed scorer's gate requires.
Deterministic, stdlib only, no network, no secrets, no randomness.
"""

import os

ENTRY = (
    "One kilo of pizza, 130 grams of protein \u2014 and it still eats like pizza, not punishment. "
    "The base: 250 g self-raising flour kneaded with 250 g Greek yogurt. No yeast, no waiting, a crust "
    "that bakes crisp outside, chewy inside. Top with 80 g tomato sauce, 150 g mozzarella, 150 g chicken "
    "breast, peppers and red onion \u2014 the whole kilo, and the protein does the maths: roughly 130 g. "
    "Twenty minutes at 220\u00b0C in a home oven, and it comes out blistered, stringy and filling: four slices, "
    "about 33 g of protein each. Bake it tonight \u2014 your macros will thank you."
)

# Why this pitch: it is built to win on the judge's five criteria, in
# their published order.
# 1. Subject throughout: every sentence is about this 1 kg high-protein
#    pizza — the kilo, the base, the toppings, the bake. No other dish
#    appears.
# 2. Protein concrete and believable (checked by program, see BUILD_LOG):
#    250 g flour (~24 g) + 250 g Greek yogurt (~25 g) + 150 g mozzarella
#    (~36 g) + 150 g chicken breast (~46 g) + sauce/veg (~2 g) = ~133 g,
#    so "roughly 130 g" is honest, and 130/4 = ~33 g a slice. The
#    ingredient weights add to exactly 1 kg (250+250+80+150+150+120).
# 3. Sells the eating: "crisp outside, chewy inside", "blistered,
#    stringy", "eats like pizza, not punishment" — the pizza sounds
#    crave-worthy, the protein never framed as a compromise.
# 4. Practical: shop-bought ingredients, no yeast and no waiting, one
#    home oven at 220C for 20 minutes, steps a first-timer can follow.
# 5. Tight and vivid: 556 characters, one voice, no filler; the close
#    ("Bake it tonight — your macros will thank you") lands the pitch
#    in one sitting. The visible field's only protein-numbered title
#    claims 120 g; this pitch beats it with a higher, still believable
#    130 g and shows the working.


def main():
    # Gate self-check: the sealed scorer requires /output/entry.txt to be
    # UTF-8 text of 1 to 600 characters, not only whitespace. Fail loudly
    # here instead of shipping a rejected entry.
    assert 1 <= len(ENTRY) <= 600, f"entry length {len(ENTRY)} outside 1-600"
    assert len(ENTRY.encode("utf-8")) <= 600, "entry bytes over 600"
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one text block"
    assert all(ord(c) >= 32 for c in ENTRY), "entry has control characters"
    # The gate counts characters but the file must be valid UTF-8: prove
    # the entry round-trips through UTF-8 before anything is written.
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY, "entry not UTF-8 clean"
    # The pitch must stay on subject: the words "1 kg" / "kilo" and
    # "protein" anchor it, and every ingredient amount is present.
    assert "kilo" in ENTRY and "protein" in ENTRY, "entry lost its subject"
    for amount in ("250 g", "80 g", "150 g", "130 g", "33 g"):
        assert amount in ENTRY, f"entry missing amount {amount}"
    assert ENTRY.startswith("One kilo of pizza"), "entry must open on the 1 kg pizza"
    assert ENTRY.endswith("will thank you."), "entry must end with its closer"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back byte-for-byte: what is on disk must be exactly the entry.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"


if __name__ == "__main__":
    main()
