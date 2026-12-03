import os

# Why this entry won: classic French-style omelette — the most precise
# times and heat of the three candidates, with inventive variations that
# still work in an ordinary kitchen (no special equipment needed).
ENTRY = """THE GOLDEN 3-EGG OMELETTE (serves 1)

Whisk 3 large eggs, 1 tbsp milk, a pinch of salt and pepper, 20 seconds, until pale and frothy.
Melt 1 tbsp butter in a 20 cm non-stick pan over medium-low heat until it foams, about 30 seconds.
Pour in the eggs. Stir gently with a spatula for 20 seconds, then let them set, undisturbed, 45 seconds. Scatter 30 g grated cheddar and 2 tbsp chopped chives over one half. Fold the empty half over, slide onto a warm plate.

VARIATIONS: 1) Mushroom & thyme \u2014 fry 50 g sliced mushrooms 2 minutes before the eggs, add a pinch of thyme. 2) Smoked salmon & cream cheese \u2014 swap the cheddar for 30 g salmon and 1 tbsp cream cheese, add dill.

TIPS: 1) Medium-low heat keeps it golden, never browned. 2) Pull the pan off the heat 30 seconds early \u2014 the eggs finish cooking on the plate. 3) Never over-beat or over-cook; a slightly soft centre means fluffy, not rubbery."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
