# One Perfect Dish: The Indonesian Recipe Bounty - make.fun entry
# Program/v1 harness: this program writes the entry text to /output/entry.txt.
import os

TEXT = (
    "Nasi Goreng Kampung (village fried rice, serves 2). Ingredients: 300g "
    "cold day-old rice; 2 eggs; 150g chicken thigh, diced; 3 shallots, 2 "
    "garlic cloves and 2 red chillies pounded to a paste; 2 tbsp kecap "
    "manis (sweet soy); 1 tsp terasi (shrimp paste); 1 tsp salt; 2 spring "
    "onions, sliced; cucumber and kerupuk crackers to serve. Steps: 1) Fry "
    "the paste and terasi in 2 tbsp oil until fragrant and darkened, about "
    "2 minutes. 2) Add chicken and stir-fry until cooked through. 3) Push "
    "aside and scramble the eggs in the same wok. 4) Add rice, kecap manis "
    "and salt; toss over the highest heat until the grains are glossy, "
    "separated and slightly charred at the edges, 3-4 minutes. 5) Fold in "
    "spring onions, rest 1 minute, and serve with cucumber, kerupuk and a "
    "fried egg on top. The secrets: cold rice, a ripping-hot wok, and "
    "never skimping on the kecap manis."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)

    for p in ("/output/entry.txt", "entry.txt"):
        if os.path.exists(p):
            os.chmod(p, 0o644)
if __name__ == "__main__":
    main()
