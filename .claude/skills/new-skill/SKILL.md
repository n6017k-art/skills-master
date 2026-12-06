---
name: new-skill
description: Scaffold a new Claude Code skill in this repo under .claude/skills/ using the bundled template, then validate it. Use when the user asks to create, add, start or scaffold a new skill.
---

# New Skill

Create a new Claude Code skill in this repository.

## Steps

1. Ask for (or infer) the skill's purpose. Derive a `name`: lowercase letters,
   digits and hyphens only, max 64 characters (e.g. `pdf-summary`).
2. Create `.claude/skills/<name>/SKILL.md` by copying
   [assets/SKILL.template.md](assets/SKILL.template.md).
   The `name` in the frontmatter MUST equal the folder name.
3. Write the `description` carefully: it is the only part Claude sees before
   deciding to load the skill. State what it does AND when to use it, including
   the words a user would naturally say.
4. Keep the body short and imperative (aim for under ~500 lines). Move long
   reference material to `references/` and runnable helpers to `scripts/`
   inside the new skill's folder, and link to them from SKILL.md.
5. Run the validator and fix anything it reports:
   `python scripts/validate_skills.py`
6. Tell the user how to try it: type `/<name>` in Claude Code, or just
   describe the task and let Claude pick the skill up from its description.

## Rules

- Never put skills anywhere other than `.claude/skills/` in this repo.
- No secrets, tokens or personal data in skill files.
