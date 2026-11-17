---
name: Replay a triage or selection rule with only runs before a cut-off
kind: technique
attached_to:
  - {to: score-decisions-as-made, as: technique}
---
When evaluating triage, shadow or replayed test selection, let each decision use only runs recorded before its cut-off, never later outcomes.

## Sources
- notes/items/gh-pramodbasavarajmenasi-siftwise.md: the tool's no-peeking rule for its evals
- sources/repos/PramodBasavarajMenasi__siftwise.md: ARCHITECTURE.md no-peeking rule; later stats never enter triage, so an old run gets the answer it would have got live

## History
- 2026-11-16 b38: created from siftwise
- 2026-11-17 b102: Sources line from the siftwise repo study
