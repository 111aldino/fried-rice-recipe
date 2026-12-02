import os

ENTRY_TEXT = """MISO-BROWN BUTTER FRIED RICE (serves 2)
3 cups cold cooked white rice (day-old)
Sauce: 1.5 Tbsp miso, 1 Tbsp soy sauce, 1 tsp sugar, 1 tsp rice vinegar, 1 tsp sesame oil, 1/2 tsp pepper
Protein: 150g peeled shrimp, 2 beaten eggs + salt
Veg: 1/2 cup peas, 3 spring onions sliced, 80g shiitake sliced
Aromatics: 3 garlic minced, 1 tsp ginger grated, 30g butter; finish: 1 tsp sesame, 1/2 nori, lime

Steps:
1. HIGH: wok smoking. Butter 30s nut-brown.
2. MED-HIGH: garlic+ginger 20s; shiitake 2 min. Push aside.
3. Shrimp 90s pink; eggs 40s soft scramble.
4. HIGH: rice, break clumps, 60s still for char, toss 2 min.
5. Sauce round edge, toss 1 min; peas+onion 30s. Off heat: finish.

Variations:
A) 150g chicken thigh for shrimp + 1 tsp gochujang in sauce.
B) Veg: 150g tofu crisped 3 min, extra shiitake, no egg, +1 Tbsp yeast flakes.

3 tips - separate, smoky, not mushy:
1. Cold dry rice only (tray 15 min).
2. Smoking wok, small batches; sear not steam.
3. Sauce last on hot edge; max 4 min."""

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()
