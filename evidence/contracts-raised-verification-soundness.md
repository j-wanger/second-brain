---
name: "Stating preconditions raised spec soundness sharply"
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
With contracts, verification soundness was 67-81% against 11.5-13% with postconditions only, though test-set correctness was similar (74-89% against 59-87%); 76-82% of postcondition-only failures came from invalid inputs.

## Sources
- notes/items/arxiv-org-abs-2510-12702.md: Table 1, HumanEval+; small benchmarks, possible memorisation

## History
- 2026-11-16 b55: created, from the NL2Contract paper note
