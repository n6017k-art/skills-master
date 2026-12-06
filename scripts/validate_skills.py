"""Validate every skill under .claude/skills/ against the Agent Skills format.

Usage: python scripts/validate_skills.py
Exit code 0 = all good, 1 = problems found. Standard library only.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / ".claude" / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def parse_frontmatter(text):
    """Return a dict of top-level `key: value` pairs from the YAML frontmatter."""
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    fields = {}
    for line in text[3:end].splitlines():
        m = re.match(r"^([A-Za-z][\w-]*):\s*(.*)$", line)
        if m:
            fields[m.group(1)] = m.group(2).strip().strip("\"'")
    return fields


def check_skill(skill_dir):
    errors = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return ["missing SKILL.md"]

    text = skill_md.read_text(encoding="utf-8")
    fm = parse_frontmatter(text)
    if fm is None:
        return ["SKILL.md must start with YAML frontmatter between '---' lines"]

    name = fm.get("name", "")
    desc = fm.get("description", "")
    if not name:
        errors.append("frontmatter is missing 'name'")
    elif name != skill_dir.name:
        errors.append(f"name '{name}' must match folder name '{skill_dir.name}'")
    elif len(name) > 64 or not NAME_RE.match(name):
        errors.append("name must be lowercase letters/digits/hyphens, max 64 chars")

    if not desc:
        errors.append("frontmatter is missing 'description'")
    elif len(desc) > 1024:
        errors.append(f"description is {len(desc)} chars (max 1024)")
    elif len(desc) < 40:
        errors.append("description is very short; say what it does AND when to use it")

    lines = text.count("\n")
    if lines > 500:
        errors.append(f"SKILL.md is {lines} lines; move detail into references/")
    return errors


def main():
    if not SKILLS_DIR.is_dir():
        print(f"No skills folder at {SKILLS_DIR}")
        return 1
    skills = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    failed = 0
    for skill in skills:
        errors = check_skill(skill)
        status = "OK  " if not errors else "FAIL"
        print(f"{status} {skill.name}")
        for e in errors:
            print(f"     - {e}")
        failed += bool(errors)
    print(f"\n{len(skills) - failed}/{len(skills)} skills valid")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
