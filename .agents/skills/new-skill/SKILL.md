---
name: new-skill
description: Scaffold a new agent skill in this repo under .agents/skills/ using the shared template, then validate it. Use when the user asks to create, add, start or scaffold a new skill.
---

# New Skill

Create a new skill in this repository following the open Agent Skills format,
so it works in both Claude Code and GitHub Copilot.

## Steps

1. Ask for (or infer) the skill's purpose. Derive a `name`: lowercase letters,
   digits and hyphens only, max 64 characters (e.g. `pdf-summary`).
2. Create `.agents/skills/<name>/SKILL.md` by copying `templates/SKILL.template.md`.
   The `name` in the frontmatter MUST equal the folder name.
3. Write the `description` carefully: it is the only part the agent sees before
   deciding to load the skill. State what it does AND when to use it, including
   the words a user would naturally say.
4. Keep the body short and imperative (aim for under ~500 lines). Move long
   reference material to `references/` and runnable helpers to `scripts/`, and
   link to them from SKILL.md.
5. Run the validator and fix anything it reports:
   `python scripts/validate_skills.py`
6. Tell the user how to try it: in Claude Code type `/<name>` (or just describe
   the task); in Copilot Chat agent mode type `/<name>` or describe the task.

## Rules

- Never put skills anywhere other than `.agents/skills/` in this repo.
- Do not create files under `.claude/skills/` directly: it is a link to `.agents/skills/`.
- No secrets, tokens or personal data in skill files.
