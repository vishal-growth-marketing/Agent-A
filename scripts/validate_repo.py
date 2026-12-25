#!/usr/bin/env python3
"""Structural checks for the Agent-A repository.

Run from the repository root:  python3 scripts/validate_repo.py
Exits non-zero on any error. Uses only the Python standard library.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def frontmatter(text: str) -> dict[str, str] | None:
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    fields: dict[str, str] = {}
    current = None
    for line in m.group(1).splitlines():
        if re.match(r"^[A-Za-z_-]+:", line):
            key, _, value = line.partition(":")
            current = key.strip()
            fields[current] = value.strip().lstrip(">|").strip()
        elif current and line.startswith(" "):
            fields[current] = (fields[current] + " " + line.strip()).strip()
    return fields


# 1. Manifests parse and agree.
manifests = {}
for name in ("plugin.json", "marketplace.json"):
    path = ROOT / ".claude-plugin" / name
    try:
        manifests[name] = json.loads(path.read_text())
    except FileNotFoundError:
        err(f".claude-plugin/{name} is missing")
    except json.JSONDecodeError as e:
        err(f".claude-plugin/{name} is not valid JSON: {e}")

plugin = manifests.get("plugin.json", {})
for key in ("name", "version", "description"):
    if not plugin.get(key):
        err(f"plugin.json has no '{key}'")

# 2. Every role is a folder with a SKILL.md whose name matches the folder.
role_dirs = sorted(
    [p for p in (ROOT / "skills").iterdir() if p.is_dir()]
    + [p for p in (ROOT / "orchestra").iterdir() if p.is_dir()]
)
for stray in list((ROOT / "skills").glob("*.md")) + list((ROOT / "orchestra").glob("*.md")):
    err(f"{stray.relative_to(ROOT)}: role files must be <name>/SKILL.md, not loose .md files")

for d in role_dirs:
    skill = d / "SKILL.md"
    rel = skill.relative_to(ROOT)
    if not skill.exists():
        err(f"{d.relative_to(ROOT)}/ has no SKILL.md")
        continue
    fm = frontmatter(skill.read_text())
    if fm is None:
        err(f"{rel}: missing YAML frontmatter")
        continue
    if fm.get("name") != d.name:
        err(f"{rel}: name '{fm.get('name')}' does not match folder '{d.name}'")
    if "constitution, rule 3" not in skill.read_text().lower() and d.name != "team-leader":
        err(f"{rel}: must state the penalty rule (Constitution, Rule 3)")
    desc = fm.get("description", "")
    if not desc:
        err(f"{rel}: missing description")
    elif "use " not in desc.lower():
        err(f"{rel}: description should say when to use the skill ('Use when …')")
    if len(desc) > 1024:
        err(f"{rel}: description is {len(desc)} characters (max 1024)")

# 2b. Every specialist skill has a complete METHOD and an output template.
METHOD_PARTS = ("# METHOD", "## Inputs", "## Where the data comes from",
                "## Steps", "## If data is missing", "## Done when")
for d in sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir()):
    skill = d / "SKILL.md"
    if not skill.exists():
        continue
    text = skill.read_text()
    rel = skill.relative_to(ROOT)
    for part in METHOD_PARTS:
        if not re.search(rf"^{re.escape(part)}\s*$", text, re.M):
            err(f"{rel}: METHOD is missing '{part}'")
    if "method-standard.md" not in text:
        err(f"{rel}: METHOD must reference governance/method-standard.md")
    out = re.search(r"^# OUTPUT( CONTRACT)?\s*$", text, re.M)
    if not out:
        err(f"{rel}: missing '# OUTPUT' section")
    elif "```markdown" not in text[out.end():]:
        err(f"{rel}: '# OUTPUT' needs a ```markdown output template")
    elif "Confidence" not in text[out.end():]:
        err(f"{rel}: output template must include Confidence")

# 3. Every ${CLAUDE_PLUGIN_ROOT}/path referenced anywhere exists.
ref = re.compile(r"\$\{CLAUDE_PLUGIN_ROOT\}/([A-Za-z0-9_./<>-]+)")
for md in ROOT.rglob("*.md"):
    if ".git" in md.parts:
        continue
    for target in ref.findall(md.read_text()):
        target = target.rstrip(".,)`")
        if "<" in target:  # placeholder such as orchestra/<gate>/SKILL.md
            continue
        if not (ROOT / target).exists():
            err(f"{md.relative_to(ROOT)}: references missing file {target}")

# 4. No leftover template placeholders in public docs.
for md in [ROOT / "README.md", ROOT / "SECURITY.md"]:
    text = md.read_text()
    for bad in ("YOUR_USERNAME", "Use this section to tell people"):
        if bad in text:
            err(f"{md.relative_to(ROOT)}: contains placeholder text '{bad}'")

if errors:
    print("Agent-A repository check FAILED:\n")
    for e in errors:
        print(f"  ✗ {e}")
    sys.exit(1)

print(f"Agent-A repository check passed: {len(role_dirs)} roles, manifests OK.")
