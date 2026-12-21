#!/usr/bin/env python3
"""Copy the harness files this skill carries into .harness/ of the project it is run from."""
import filecmp
import shutil
from pathlib import Path

source, target = Path(__file__).resolve().parents[1] / "harness", Path.cwd() / ".harness"
changed = 0
for file in sorted(p for p in source.rglob("*") if p.is_file()):
    inside = file.relative_to(source)
    to = target / ("bin" / inside.relative_to("programs") if inside.parts[0] == "programs" else inside)
    if not to.exists() or not filecmp.cmp(file, to, shallow=False):
        to.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(file, to)
        changed += 1
print(f"gantry: {changed} file(s) written to {target}")
