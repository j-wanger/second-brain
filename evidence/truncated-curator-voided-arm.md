---
name: One truncated curator call voided a memory arm
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
One memory's extraction call cut off at its default 4096 output tokens stored 0 units and won 0.062; at 16384 it stored 20 and won 0.562. Lifting a 256-token answer cap to 512 raised another arm 0.667 to 1.000.

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: docs/running.md and settings notes; PropWorld, 33 curator calls, one run per budget

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
