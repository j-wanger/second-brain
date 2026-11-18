---
name: Probe for merge conflicts before work is spent
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Probe for merge conflicts with other parallel worktrees and with freshly fetched main before work is spent, not only at merge time; run the same merge call the landing step runs, so the two cannot disagree.

## Sources
- notes/items/gh-clash-sh-clash.md: clash checks a file against other worktrees before an agent edits it; fetch-first and same-call rules are the note's (inferred)
- notes/items/arxiv-org-abs-2604-03551.md: the note proposes dry-running a merge of each lane tip against current main and the other live tips with git merge-tree --write-tree before launching or landing, recording conflicting files; textual conflicts only (unmeasured)

## History
- 2026-11-16 b45: created from the clash study
- 2026-11-17 b83: Sources line added from AgenticFlict
- 2026-11-17 b118: Sources line from the clash repo study; statement unchanged
- 2026-11-17 f-b118: clash repo Sources line removed (verifier b118: the b45 line already cites the same pre-edit probe)
