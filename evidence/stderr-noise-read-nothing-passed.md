---
name: Git stderr output made a secret scan read nothing and pass
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
When git wrote to stderr (a git-crypt filter, or a container refusing a dubious-ownership checkout), a secret scanner stopped reading, read about 0 bytes, and still reported no leaks with exit 0.

## Sources
- notes/items/gh-gitleaks-gitleaks-issues-2129.md: traced in code; open issue with three fix PRs unmerged; the pre-commit path is inferred to share the flaw

## History
- 2026-11-16 b45: created from the gitleaks issue 2129 study
