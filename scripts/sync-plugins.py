#!/usr/bin/env python3
"""Copy skills/<name>/ into plugins/<plugin>/skills/<name>/ for each Claude plugin.

skills/ at the repo root is the single source. The Claude plugin directory needs
each plugin as a self-contained folder (no symlinks), so the folders under
plugins/ are generated copies. Run this after editing any skill, then commit.
CI fails if the copies are out of date.
"""
import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAP = json.loads((ROOT / "scripts" / "plugin-skills.json").read_text())

for plugin, skills in MAP.items():
    dest = ROOT / "plugins" / plugin / "skills"
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    for name in skills:
        src = ROOT / "skills" / name
        if not (src / "SKILL.md").is_file():
            raise SystemExit(f"missing skills/{name}/SKILL.md (listed for {plugin})")
        shutil.copytree(src, dest / name)
    print(f"{plugin}: {len(skills)} skill(s)")

listed = {s for v in MAP.values() for s in v}
unlisted = sorted(p.name for p in (ROOT / "skills").iterdir() if p.is_dir() and p.name not in listed)
if unlisted:
    raise SystemExit("skills not in any plugin (add them to scripts/plugin-skills.json): " + ", ".join(unlisted))
