---
name: The cheapest judge may not clear a pair the deterministic diff flags
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
In a judge cascade, the cheapest judge may clear a pair alone only at confidence 0.85 or above, and never when the deterministic diff shows a tool-call difference or final-output similarity below 0.90.

## Sources
- sources/repos/lloydjf__ratchet.md: ratchet/judge/cascade.py, NANO_PASS and OUTPUT_SIMILARITY_FLOOR (ADR 0024); its result is in cheap-screen-lost-detection

## History
- 2026-11-18 b138: created from the Ratchet repo study
