---
name: "Type-aware compaction keeps constraints verbatim or reports unsafe"
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
  - {to: type-memory-by-distortion-tolerance, as: technique}
---
Classify each memory line by type. Compaction keeps every constraint and deduplicated procedure verbatim and returns COMPACTION_UNSAFE if those alone exceed the budget; the rest of the budget goes 50% to beliefs, 20% to preferences and 30% to episodic items.

## Sources
- sources/repos/searchsim-org__cikm26-knowledge-triage.md: knowledge_triage/operators.py and scripts/kt_compact.py; measured results are separate findings
- sources/repos/searchsim-org__knowledge-triage-skill.md: scripts/triage.py type_compact; exit code 2 on COMPACTION_UNSAFE, and the skill says not to use the truncated base but widen the budget or decompose

## History
- 2026-11-18 b154: created from the knowledge-triage (Compaction Cliff) repo study
- 2026-11-18 b154: also attached to type-memory-by-distortion-tolerance as technique
- 2026-11-18 b154: Sources line from the knowledge-triage skill repo study; statement unchanged
