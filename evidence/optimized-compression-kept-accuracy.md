---
name: Optimized context compression cut peak tokens and kept accuracy
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
An outcome-optimized compression instruction cut peak tokens 26-54% with accuracy near the no-compression upper bound for one large model; small agents gained up to 46%. Optimizing it cost under $2 per benchmark.

## Sources
- notes/items/arxiv-org-abs-2510-00615.md: ACON abstract and section 4; candidates were selected on the small set the feedback came from

## History
- 2026-11-16 b29: created from ACON
