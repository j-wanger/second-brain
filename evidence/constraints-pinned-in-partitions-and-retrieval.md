---
name: "Constraints are copied into every scoped partition and pinned at retrieval"
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
  - {to: type-memory-by-distortion-tolerance, as: technique}
---
When a knowledge base is split into partitions, such as for sub-agents, copy each constraint into every partition holding an item in its scope; at retrieval, pin every in-scope constraint before relevance ranking fills the remaining top-k slots.

## Sources
- sources/repos/searchsim-org__cikm26-knowledge-triage.md: knowledge_triage/operators.py; unmeasured
- sources/repos/searchsim-org__knowledge-triage-skill.md: scripts/triage.py type_decompose and type_retrieve; rules under Rules, Constraints, Safety, Conventions or Security headers count as global scope

## History
- 2026-11-18 b154: created from the knowledge-triage repo study
- 2026-11-18 b154: also attached to type-memory-by-distortion-tolerance as technique
- 2026-11-18 b154: Sources line from the knowledge-triage skill repo study; statement unchanged
