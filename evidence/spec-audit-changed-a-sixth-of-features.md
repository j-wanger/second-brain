---
name: A spec audit sent a sixth of features back for spec or test changes
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
  - {to: task-instruction-matches-hidden-tests, as: evidence+}
---
A spec sufficiency audit of 199 features found 164 OK, 23 needing spec changes and 12 needing test changes; about half the candidates a deterministic survey surfaced proved derivable, so verdicts stayed manual.

## Sources
- notes/items/gh-cooperbench-cooperbench.md: dataset/SPEC_AUDIT.md and scripts/spec_audit_survey.py

## History
- 2026-11-16 b27: created from the CooperBench repo
- 2026-11-17 b120: Sources line from the CooperBench repo study; statement unchanged
- 2026-11-17 f-b120: verifier b120 (log 16815): CooperBench repo Sources line removed; notes/items/gh-cooperbench-cooperbench.md already cites dataset/SPEC_AUDIT.md for these counts
- 2026-11-19 b170: also attached to task-instruction-matches-hidden-tests as evidence+ (consolidation): member of the new idea task-instruction-matches-hidden-tests: an audit of spec against hidden assertions changed the spec or tests of 35 features; it stays on measure-checker-on-a-panel
