from pathlib import Path

ENTRY = (
    "Whisk 1 cup flour, 1 tbsp sugar, 1 tsp baking powder, 1/4 tsp soda, pinch salt, "
    "3/4 cup buttermilk, 1 yolk, 2 tbsp brown butter; rest 10m; fold stiff white; "
    "oiled 375F pan, flip as bubbles pop, 90s."
)
out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY + "\n", encoding="ascii")
print(ENTRY)
