---
name: Scan exactly the pushed range in a pre-push hook, failing closed
aliases: [pre-push leak hook]
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
For each ref line on the hook's stdin, skip deletes, scan from the merge-base of the remote and local commits (so force-pushes after a rebase stay covered), and block the push on any non-zero scanner exit.

## Sources
- notes/items/andymadge-com-2026-03-10-git-hooks-comparison.md: planned, not yet built; a non-zero exit aborts the whole push

## History
- 2026-11-16 b7: created from the Git hook frameworks comparison
