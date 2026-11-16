---
name: Pin side inputs of a computed result to a named commit
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
When a result computed from commits also reads side inputs such as attribute files, point those inputs at a named commit, so the result depends only on hashed commits and not on the checkout.

## Sources
- notes/items/git-scm-com-docs-git-merge-tree.md: one argument, --attr-source=<main parent>, raising the git floor from 2.40 to 2.43; not built, no real failure yet

## History
- 2026-11-16 b11: created from the git merge-tree study
