---
name: Verifiers in multi-agent runs checked shallow properties and passed broken work
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
In annotated multi-agent traces, verifiers mostly checked whether code compiled or left TODOs; a chess program passed review while breaking chess rules. Systems with an explicit verifier failed less, but still often.

## Sources
- notes/items/arxiv-org-abs-2503-13657.md: MAST section 4, FC3 verification failures (premature termination 6.2%, incomplete 8.2%, incorrect 9.1%)

## History
- 2026-11-16 b50: created from MAST
