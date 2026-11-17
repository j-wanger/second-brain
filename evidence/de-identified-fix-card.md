---
name: Distil an issue-fix record into a de-identified card keyed by issue signals
kind: technique
attached_to:
  - {to: induce-routines-from-successes, as: technique}
---
Turn each closed issue-fix record into a card: problem summary, 10-18 signal keywords taken only from the issue, root cause, fix strategy, a patch digest with no raw diff, and verification, with repo names, paths and identifiers stripped.

## Sources
- notes/items/arxiv-org-abs-2601-06789.md: MemGovern scripts/experience_process.py; summary and signals form the search index
- sources/repos/QuantaAlpha__MemGovern.md: experience_process.py card keys and the global de-identification constraint

## History
- 2026-11-17 b72: created from MemGovern
- 2026-11-17 b103: Sources line from the MemGovern repo study
