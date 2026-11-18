---
name: "Precondition asserts re-raise as a different error"
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
Write one contract function per target: precondition asserts re-raise as a different error before the target is called, then postconditions are asserted on the result, so only a valid input with wrong output fails.

## Sources
- notes/items/arxiv-org-abs-2510-12702.md: Section 3.2, Figure 3b

## History
- 2026-11-16 b55: created, from the NL2Contract paper note
