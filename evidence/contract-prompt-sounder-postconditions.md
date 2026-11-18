---
name: "Contract prompting made the postconditions themselves sounder"
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
Even under the reference precondition, postconditions written under the contract prompt were about 10 points more sound; the models split them into many small asserts.

## Sources
- notes/items/arxiv-org-abs-2510-12702.md: Section 5.1

## History
- 2026-11-16 b55: created, from the NL2Contract paper note
