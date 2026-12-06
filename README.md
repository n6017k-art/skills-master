# skills-master

Best practices for building **Claude Code** agent skills and scaling them up from proof of concept.

## Layout

```
CLAUDE.md                      <- project instructions Claude Code loads every session
.claude/
  skills/                      <- project skills (committed, shared with anyone who clones)
    <skill-name>/
      SKILL.md                 <- required: YAML frontmatter (name, description) + instructions
      scripts/                 <- optional helper scripts the skill runs
      references/              <- optional long docs, loaded only when needed
      assets/                  <- optional templates/files used in output
  settings.local.json          <- personal settings (git-ignored)
scripts/validate_skills.py     <- repo tooling: checks every skill's frontmatter
```

Each skill is self-contained: everything it needs lives in its own folder.
For example, the scaffolding template ships with the skill that uses it:
`.claude/skills/new-skill/assets/SKILL.template.md`.

### Where Claude Code finds skills

| Scope | Location | Use for |
|---|---|---|
| Project | `.claude/skills/` | skills tied to this repo, shared via git |
| Personal | `~/.claude/skills/` | your own skills, available in every project |

## Build a skill

1. Ask Claude: *"create a new skill that ..."*. The `new-skill` skill scaffolds it. Or copy the template to `.claude/skills/<name>/SKILL.md` yourself.
2. Rules: `name` must match the folder name (lowercase, hyphens, 64 characters or fewer). `description` must say **what the skill does and when to use it** (1024 characters or fewer).
3. Validate: `python scripts/validate_skills.py`
4. Try it, adjust the description until the skill triggers reliably, and commit.

## Use skills

| | Claude Code |
|---|---|
| Explicit | type `/commit-message` |
| Automatic | describe the task; Claude loads a skill when its description matches |
| See what's loaded | `/skills` |

How it works (progressive disclosure): at startup Claude sees only each skill's `name` and `description`. It reads the full `SKILL.md` only when a task matches, and reads `scripts/`, `references/` and `assets/` only if the instructions point to them. This is why the description matters most.

## Learn from existing skills

- [anthropics/skills](https://github.com/anthropics/skills): Anthropic's official example skills (document handling, skill-creator, and more).
- [agentskills.io](https://agentskills.io): the open format specification.
- To try one: copy its folder into `.claude/skills/`, **read its SKILL.md and any scripts first**, then validate.

## Skills included

| Skill | Purpose |
|---|---|
| `new-skill` | Scaffold and validate a new skill in this repo |
| `commit-message` | Draft a Conventional Commits message from staged changes |

## Roadmap

- GitHub Copilot support (shared skills folder and instructions) will be added later.
