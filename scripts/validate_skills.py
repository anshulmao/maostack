#!/usr/bin/env python3
"""Read-only structural checks for portable skills; no network access."""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1] / "skills"
errors = []
count = 0
for folder in sorted(root.iterdir()):
    if not folder.is_dir():
        continue
    count += 1
    f = folder / "SKILL.md"
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", folder.name):
        errors.append(f"{folder.name}: invalid slug")
    if not f.is_file():
        errors.append(f"{folder.name}: missing SKILL.md")
        continue
    txt = f.read_text(encoding="utf-8")
    match = re.match(r"^---\r?\n(.*?)\r?\n---(?:\r?\n|$)", txt, re.S)
    if not match:
        errors.append(f"{folder.name}: missing frontmatter")
        continue
    if not re.search(r"(?m)^name:\s*"+re.escape(folder.name)+r"\s*$", match[1]):
        errors.append(f"{folder.name}: name must match folder")
    if not re.search(r"(?m)^description:\s*\S", match[1]):
        errors.append(f"{folder.name}: missing description")
    for path in folder.rglob("*"):
        if path.is_symlink():
            errors.append(f"{folder.name}: symlink not allowed: {path.relative_to(folder)}")
if not count:
    errors.append("No skills found")
for error in errors:
    print(error, file=sys.stderr)
print(f"{count} skills checked; {len(errors)} errors")
raise SystemExit(bool(errors))
