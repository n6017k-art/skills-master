#!/usr/bin/env sh
# macOS/Linux: link .claude/skills -> .agents/skills so Claude Code sees the shared skills.
set -e
cd "$(dirname "$0")/.."
mkdir -p .claude
if [ -L .claude/skills ]; then
  echo ".claude/skills is already linked -> $(readlink .claude/skills)"
elif [ -e .claude/skills ]; then
  echo ".claude/skills exists as a real folder. Move its skills into .agents/skills, delete it, then re-run." >&2
  exit 1
else
  ln -s ../.agents/skills .claude/skills
  echo "Linked .claude/skills -> .agents/skills"
fi
