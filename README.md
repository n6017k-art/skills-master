# skills-master

Best practices for building agent skills, and scaling them up from proof of concept, with **Claude Code** and **GitHub Copilot** sharing one skills folder.

## Layout

```
.agents/skills/            <- the ONLY place skills live (open Agent Skills format)
  <skill-name>/
    SKILL.md               <- required: YAML frontmatter (name, description) + instructions
    scripts/               <- optional helper scripts
    references/            <- optional long docs, loaded only when needed
    assets/                <- optional templates/files used in output
.claude/skills  -> .agents/skills   (local junction/symlink, git-ignored)
templates/SKILL.template.md         <- copy this to start a new skill
scripts/validate_skills.py          <- checks every skill's frontmatter
scripts/link-skills.ps1 / .sh       <- creates the .claude/skills link
```

### Why `.agents/skills` plus a link?

| Tool | Project skill folders it reads |
|---|---|
| GitHub Copilot (VS Code agent mode, Copilot CLI, cloud agent) | `.github/skills`, `.claude/skills`, **`.agents/skills`** |
| Claude Code | **`.claude/skills`** only |

Copilot reads `.agents/skills` natively. Claude Code doesn't, so `.claude/skills` is a link to the same folder. Copilot also reads `.claude/skills`, so it may list each skill twice. If that happens, remove the duplicate folder from Copilot's skill locations.

## Setup (once per clone)

```powershell
powershell -ExecutionPolicy Bypass -File scripts/link-skills.ps1   # Windows
```
```sh
sh scripts/link-skills.sh                                          # macOS/Linux
```

## Build a skill

1. Ask either agent: *"create a new skill that ..."*. The `new-skill` skill scaffolds it. Or copy `templates/SKILL.template.md` to `.agents/skills/<name>/SKILL.md` yourself.
2. Rules: `name` must match the folder name (lowercase, hyphens, 64 characters or fewer). `description` must say **what the skill does and when to use it** (1024 characters or fewer).
3. Validate: `python scripts/validate_skills.py`
4. Try it in both tools (see below), adjust the description until the skill triggers reliably, and commit.

## Shared instructions

Repository-wide conventions live in `AGENTS.md`. This gives Claude and Copilot
one shared source of truth:

- `CLAUDE.md` imports `AGENTS.md` for Claude Code.
- `.github/copilot-instructions.md` mirrors the shared conventions for GitHub
  Copilot repository instructions.
- Update `AGENTS.md` first, then keep the Copilot instruction entry point
  synchronized.

## Use skills

| | Claude Code | Copilot Chat (agent mode) |
|---|---|---|
| Explicit | type `/commit-message` | type `/commit-message` |
| Automatic | describe the task; Claude loads a skill when its description matches | same |
| See what's loaded | `/skills` | Chat view, **Configure Skills** |

How it works (progressive disclosure): at startup the agent sees only each skill's `name` and `description`. It reads the full `SKILL.md` only when a task matches, and reads `scripts/` and `references/` only if the instructions point to them. This is why the description matters most.

## Learn from existing skills

- [anthropics/skills](https://github.com/anthropics/skills): Anthropic's official example skills (document handling, skill-creator, and more).
- [github/awesome-copilot](https://github.com/github/awesome-copilot): community skills, prompts and instructions for Copilot.
- [agentskills.io](https://agentskills.io): the open format specification.
- To try one: copy its folder into `.agents/skills/`, **read its SKILL.md and any scripts first**, then validate.
- `npx skills add <owner/repo>` (Vercel `skills` CLI) can install skills from GitHub. When it asks for a destination, choose `.agents/skills`.

## Skills included

| Skill | Purpose |
|---|---|
| `new-skill` | Scaffold and validate a new skill in this repo |
| `commit-message` | Draft a Conventional Commits message from staged changes |
