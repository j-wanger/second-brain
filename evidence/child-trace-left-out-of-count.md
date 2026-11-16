---
name: A run summary missed a delegated child agent's work
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A calibration summary counted 152 tool calls; recovering a delegated child agent's trace raised it to 264, so the summary undercounted the work by about 42 percent.

## Sources
- notes/items/neurips-cc-virtual-2026-168270.md: one audited task; abstract only, full text not read

## History
- 2026-11-16 b24: created from the fresh-flags audit
