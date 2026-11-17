---
name: A diff-based modification check passed a hook that created files
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A fail-on-modify check built on git diff does not see untracked files, so a hook that creates a new file passes; the tool's maintainer confirmed the gap and put the fix on the hook.

## Sources
- notes/items/gh-pre-commit-pre-commit.md: pre-commit issue 2789

## History
- 2026-11-16 b46: created from pre-commit
