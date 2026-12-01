"""One Pack, One Seriously Upgraded Bowl.

Writes the winning recipe text to /output/entry.txt.
Deterministic, offline, standard library only.
"""

ENTRY = (
    "One pack chicken noodles + seasoning. Broth: 1 tsp white miso, 15g butter, "
    "1 tsp soy, 1/2 tsp rice vinegar, 1/4 tsp chilli flakes. Protein: 80g shredded "
    "rotisserie chicken. Veg: 50g sliced mushrooms, 30g spinach. Egg: 1 large egg. "
    "Toppings: 1 spring onion, 1 tsp sesame seeds.\n"
    "1. Boil 500ml water; add egg, cook 6 min 30 sec on medium, then ice water "
    "2 min and peel. 2. Melt butter on medium 30 sec, fry 1 minced garlic clove "
    "30 sec, stir in miso and seasoning 20 sec. 3. Add 400ml water, boil, add "
    "mushrooms and chicken, simmer 2 min. 4. Add noodles, cook 2 min 30 sec; add "
    "spinach in the last 30 sec. 5. Off heat, stir in soy, vinegar and chilli "
    "flakes; rest 1 min. Top with halved egg, onion, sesame.\n"
    "Variations: swap chicken for 80g tinned tuna, drained, plus lemon zest; or "
    "make it spicy with 1 tsp gochujang instead of miso.\n"
    "Tips: cook the egg first so the yolk stays jammy; build the flavoured base "
    "before the noodles go in; eat within 5 min, toppings on top so steam does "
    "not wilt them."
)


def main() -> None:
    import os

    # Gate: 1-1000 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY.encode("utf-8")) <= 1000, "entry out of gate"
    assert ENTRY.strip(), "entry is blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
