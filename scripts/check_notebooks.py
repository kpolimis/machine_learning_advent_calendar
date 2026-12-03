import json
import sys
from pathlib import Path

errors = []
notebooks = sorted(Path("notebooks").rglob("*.ipynb"))
if not notebooks:
    print("No notebooks found")
    sys.exit(1)
for nb_path in notebooks:
    try:
        nb = json.loads(nb_path.read_text())
    except json.JSONDecodeError as e:
        errors.append(f"{nb_path}: invalid JSON — {e}")
        continue
    if nb.get("nbformat", 0) < 4:
        errors.append(f"{nb_path}: nbformat {nb.get('nbformat')} < 4")
if errors:
    print("NOTEBOOK ERRORS:")
    for e in errors:
        print(f"  {e}")
    sys.exit(1)
print(f"OK — {len(notebooks)} notebooks valid (nbformat >= 4)")
