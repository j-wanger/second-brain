---
name: "Process rules read from the command log failed most"
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
Rules decided from the command log were 73 of 823 (9%) but held 50.3% of failures, 28.5% without unpassable disclosure rules; 'commit only after the test suite passes' failed 259 of 304 times, 'enable pre-commit' 303 of 304.

## Sources
- notes/items/arxiv-org-abs-2610-06193.md: recomputed by the note; detection after the run; some failures may be wrappers the regex missed
- notes/items/arxiv-org-abs-2610-06193.md: 'commit only after the test suite passes' failed 259 of 304; 'enable pre-commit' 303 of 304

## History
- 2026-11-16 b42: created from the repository-rule compliance benchmark
- 2026-11-16 b42: the per-rule process failures from the same source added
