---
name: Lint each file right after the agent edits it and return what is left
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
After each edit, a hook auto-fixes and formats the one file just written and returns findings the linter cannot fix to the agent (exit 2), so it answers them in the same step instead of building more edits on them.

## Sources
- sources/repos/CapeOfGoodCode__prepush-ci.md: .claude/hooks/ruff-after-edit.py; pre-commit hooks catch the same findings, but only at commit time

## History
- 2026-11-17 b90: created from the prepush-ci repo
