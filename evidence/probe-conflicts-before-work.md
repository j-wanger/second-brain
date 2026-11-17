---
name: Probe for merge conflicts before work is spent
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Probe for merge conflicts with other parallel worktrees and with freshly fetched main before work is spent, not only at merge time; run the same merge call the landing step runs, so the two cannot disagree.

## Sources
- notes/items/gh-clash-sh-clash.md: clash checks a file against other worktrees before an agent edits it; fetch-first and same-call rules are the note's (inferred)

## History
- 2026-11-16 b45: created from the clash study
