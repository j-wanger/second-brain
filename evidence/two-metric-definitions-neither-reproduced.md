---
name: With two definitions in force, neither reproduced the reported number
status: dropped
kind: finding
attached_to:
  - {to: state-the-score-definition, as: evidence+}
---
A reported net-lines-removed figure of 24,810 had two written definitions; recounting the same range gave 53,519 raw lines and 41,315 code lines, neither matching, with test folders holding 54% of the raw drop.

## Sources
- notes/items/gh-boyter-scc.md: the note author's recount with a scratch script approximating scc's line split; no script computing the reported measure was found; the fix is one pinned definition naming base commit, folders, exclusions, line kind and whether tests count

## History
- 2026-11-16 b11: created from the scc study
- 2026-11-16 f-b11: dropped (verifier b11: the figure is a project measure recounted by the note author, not a finding from scc); project content moved to consumption, general step kept as technique pin-one-metric-definition
- 2026-11-19 b169: moved from check-the-scoring-instrument to state-the-score-definition (consolidation): member of the new idea state-the-score-definition
