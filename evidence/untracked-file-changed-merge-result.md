---
name: A merge computed from commits also read uncommitted checkout files
kind: finding
attached_to:
  - {to: bind-check-to-hash, as: evidence-}
---
In experiments, a merge computed from two commits ran a custom merge driver named by an untracked attributes file in the checkout, while an attribute check against the parent commit reported nothing, so a probe of tracked files missed it.

## Sources
- notes/items/git-scm-com-docs-git-merge-tree.md: git 2.50.1 experiments (case 3); mechanism verified, impact inferred; a clean-tracked-files check cannot see untracked inputs

## History
- 2026-11-16 b11: created from the git merge-tree study
