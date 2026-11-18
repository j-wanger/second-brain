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
- sources/repos/clash-sh__clash.md: the repo study: a PreToolUse hook on Write, Edit and MultiEdit returns ask with the reason as context; the in-memory three-way merge sees only committed HEADs, uncommitted edits only as a per-file changed check

## History
- 2026-11-16 b45: created from the clash study
- 2026-11-17 b83: Sources line added from AgenticFlict
- 2026-11-17 b118: Sources line from the clash repo study; statement unchanged
