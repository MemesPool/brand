#!/usr/bin/env python3
"""Check that colors.json and tokens.css hold the same values. Exit 1 on any difference."""
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
data = json.loads((root / "colors.json").read_text())
css = (root / "tokens.css").read_text()


def kebab(name: str) -> str:
    return re.sub(r"([A-Z])", lambda m: "-" + m.group(1).lower(), name)


declared = dict(re.findall(r"--mp-([a-z0-9-]+):\s*([^;]+);", css))
errors = []

for key, entry in data["colors"].items():
    token = kebab(key)
    want = entry["hex"].lower()
    got = declared.get(token, "").strip().lower()
    if got != want:
        errors.append(f"--mp-{token}: tokens.css has {got or 'nothing'}, colors.json has {want}")

for key, entry in data["fonts"].items():
    token = f"font-{key}"
    want = f'"{entry["family"]}", {entry["fallback"]}'
    got = declared.get(token, "").strip()
    if got != want:
        errors.append(f"--mp-{token}: tokens.css has {got or 'nothing'}, colors.json has {want}")

expected = {kebab(k) for k in data["colors"]} | {f"font-{k}" for k in data["fonts"]}
for token in declared:
    if token not in expected:
        errors.append(f"--mp-{token}: in tokens.css but not in colors.json")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print("tokens in sync")
