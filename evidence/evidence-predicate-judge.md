---
name: "A code judge with one evidence predicate and an unresolved state"
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
  - {to: grader-surfaces-uncertainty, as: technique}
---
Decide each finding with code, not a model: one predicate says what counts as evidence. Refutation evidence beats finding evidence; if the refuter could not run, the finding stays but is marked unresolved; no evidence drops it.

## Sources
- notes/items/gh-saphan-ai-proven.md: Proven internal/agent/judge/judge.go, 189 lines, EvidenceCounts
- sources/repos/saphan-ai__proven.md: Proven internal/agent/judge/judge.go EvidenceCounts; a finding with no evidence is dropped, not softened

## History
- 2026-11-16 b28: created, from Proven
- 2026-11-18 b154: Sources line from the Proven repo study; statement unchanged
