---
name: Score an oracle against both the intended behaviour and the code
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
Run each input through three standards, the implementation, a requirement-derived reference oracle and the generated oracle, and compare all three pairs, to tell whether the oracle encodes intent or the code.

## Sources
- notes/items/arxiv-org-abs-2607-10277.md: Section 4.6; the reference oracle and inputs are hand-built, so author interpretation enters twice

## History
- 2026-11-17 b79: created from the business-requirements oracle pilot
