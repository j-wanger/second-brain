---
name: "Pinning in-scope constraints at retrieval kept all of them"
kind: finding
attached_to:
  - {to: type-memory-by-distortion-tolerance, as: evidence+}
---
Retrieval that pins every in-scope constraint before relevance ranking reached 100% recall@50 for those constraints, against 73% for the best single-shot model retriever, with no reported loss on ordinary relevance.

## Sources
- sources/repos/searchsim-org__knowledge-triage-skill.md: references/operators.md, citing the paper's corpora; not reproduced in this repo

## History
- 2026-11-18 b154: created from the knowledge-triage skill repo study
