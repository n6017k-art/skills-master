# Project instructions

This repo is for learning to build and use Claude Code agent skills.

- Skills live in `.claude/skills/<name>/SKILL.md`.
- New skills start from `.claude/skills/new-skill/assets/SKILL.template.md`. The frontmatter `name` must equal the folder name.
- After adding or editing a skill, run `python scripts/validate_skills.py` and fix any failures.
- Keep each SKILL.md short and imperative. Put long material in `references/`, runnable code in `scripts/`, and output templates in `assets/`, all inside the skill's folder.
- Repo-level tooling (validators, CI helpers) goes in the top-level `scripts/`, not inside a skill.
