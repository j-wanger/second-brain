---
name: A third of benchmark passes leaked the fix, a third rode weak tests
aliases: [SWE-Bench+ audit]
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
  - {to: freeze-memory-before-scoring, as: evidence+}
---
Of 251 passes by one coding agent, 32.67% had the solution in the issue text and 31.08% passed weak tests with incorrect, incomplete or wrong-place fixes; 30.27% were valid alternative fixes.

## Sources
- notes/items/arxiv-org-abs-2410-06992.md: SWE-Bench+ Table 1; three authors compared each patch with the gold patch by hand; one agent studied in depth; the paper's headline numbers disagree with each other

## History
- 2026-11-16 b9: created from SWE-Bench+
