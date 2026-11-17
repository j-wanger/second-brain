---
name: Most files conflicting between agent pull requests were source
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence-}
---
In a merge replay of agent pull requests, 84.4% of 1,646 conflicted files were source; without two pairs that held 1,140 of those files, source was 66% of 506.

## Sources
- notes/items/arxiv-org-abs-2607-04697.md: the paper's headline share, and the note author's re-analysis without the two pairs; in one other repository the note's own replay found mostly generated-doc conflicts
- sources/repos/Quantum535__concurrent-agentic-prs-replication.md: replication package README; categories set by file name and extension rules in analyze.py

## History
- 2026-11-16 f-b33: created (verifier b33, log 4360): the source share limits the claim that conflicts sit in bookkeeping, not source
- 2026-11-17 b103: Sources line from the replication package
