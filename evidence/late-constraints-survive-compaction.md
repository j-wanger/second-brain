---
name: Later-stated constraints survived compaction better; process ones least
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
Across compactors, side constraints stated later in the context survived compaction better, tracking closeness to the compaction instruction; process constraints were kept least, and no constraint type passed 36% retention averaged over three datasets.

## Sources
- sources/repos/ZhiqiEliWang__compaction-integrity.md: project page of "Lost in Context Compaction"; 100K-token contexts, 15 hand-written injected constraints, retention judged by one model

## History
- 2026-11-17 b109: created from the compaction-integrity repo study
