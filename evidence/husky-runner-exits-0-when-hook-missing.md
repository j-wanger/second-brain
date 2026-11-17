---
name: A hook runner exits 0 when its hook file is missing or an env var is set
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
Read in code, a git hook manager's runner exits 0 when HUSKY=0 and when the hook file is missing, so a fresh linked worktree without the install step would commit with no hook at all.

## Sources
- notes/items/gh-anthropics-claude-code-issues-40117.md: husky v9.1.7 runner script and index.js; inferred from the source, not reproduced

## History
- 2026-11-16 b63: created from a Claude Code issue on hook bypass
