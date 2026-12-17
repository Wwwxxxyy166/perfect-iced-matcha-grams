import os

# Grams, 75C water, layered pour: cafe ratio without the cafe queue.
ENTRY = """Iced Matcha Latte (1 glass)
4g ceremonial matcha
60g water at 75°C
180g cold milk
10g honey/syrup
120g ice

1. Sift matcha into a bowl, add water, whisk fast in an M shape 20 seconds until frothy, no clumps.
2. Stir sweetener into milk. Fill glass with ice, pour milk in.
3. Pour matcha slowly over a spoon's back so it layers green on top. Stir and drink.

Tip: water over 80°C makes matcha bitter; 75°C keeps it sweet. 4g to 180g milk is the cafe ratio — less is milky, more turns grassy."""
LIMIT = 500

assert 1 <= len(ENTRY) <= LIMIT

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
