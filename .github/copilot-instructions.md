# Agent instructions

This repo is for learning to build and use agent skills shared by Claude Code and GitHub Copilot.

- Skills live only in `.agents/skills/<name>/SKILL.md`. `.claude/skills` is a link to that folder; never create files in it directly.
- New skills start from `templates/SKILL.template.md`. The frontmatter `name` must equal the folder name.
- After adding or editing a skill, run `python scripts/validate_skills.py` and fix any failures.
- Keep each SKILL.md short and imperative. Put long material in `references/` and runnable code in `scripts/`.

## Switching tools

- Keep repository-wide rules in `AGENTS.md`.
- Claude Code loads `CLAUDE.md`, which imports `AGENTS.md`.
- GitHub Copilot loads `.github/copilot-instructions.md`, which mirrors `AGENTS.md`.
- Update `AGENTS.md` first, then keep the Copilot entry point synchronized.
