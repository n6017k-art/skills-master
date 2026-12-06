---
name: commit-message
description: Write a Conventional Commits style git commit message from the staged changes. Use when the user asks to write, draft or suggest a commit message, or to commit their changes.
---

# Commit Message

## Steps

1. Run `git diff --staged` (if nothing is staged, run `git status` and ask the
   user what to stage instead of guessing).
2. Pick one type: `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `build`, `ci`, `perf`.
3. Add an optional scope from the main folder or area touched, e.g. `feat(skills):`.
4. Write the subject: imperative mood, lowercase, no trailing period, max 72 chars.
5. If the change is not obvious, add a body after a blank line explaining *why*,
   wrapped at 72 characters.
6. Show the message to the user. Only run `git commit` if they asked you to commit.

## Example

```
feat(skills): add commit-message skill

Gives Claude and Copilot a shared, repeatable way to draft
Conventional Commits messages from the staged diff.
```
