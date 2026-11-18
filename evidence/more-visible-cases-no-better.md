---
name: Past two visible cases, more did not help
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
Going from 0 to 2 visible dev cases added about 30 points; four cases added nothing on one task and dropped another from 33.5 to 15.2. Three runs per cell, large spread.

## Sources
- notes/items/arxiv-org-abs-2610-13361.md: AgentSWE Table 2

## History
- 2026-11-16 b52: created from AgentSWE
- 2026-11-16 f-b52: moved from refine-to-green-overfits to the new idea few-visible-examples-for-builders (verifier b52, log 7824): going from 0 to 2 visible cases helped, so it does not support overfitting to visible checks
