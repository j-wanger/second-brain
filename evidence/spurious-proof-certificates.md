---
name: Most wrong certifier verdicts came from translation steps, not the prover
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Of wrong verdicts, 69% came from the agent linking tests to spec, 20% from the spec, 8% from test transcription and none from Lean; 6 of 60 audited certificates were spurious, so a proof covers the formalization, not the task.

## Sources
- notes/items/arxiv-org-abs-2610-09159.md: SpecGuard appendix C

## History
- 2026-11-17 b75: created from SpecGuard
- 2026-11-19 b169: moved from check-the-scoring-instrument to measure-checker-on-a-panel (consolidation): a passing proof checker certified wrong work in 6 of 60 audited cases, since it checks the formalization, not the task
