---
name: Validation and test scores barely correlated on some tasks
kind: finding
attached_to:
  - {to: many-comparisons-inflate-the-best, as: evidence+}
---
In prompt optimisation, validation-to-test correlation was near zero on one benchmark for both models and on another for one model, so selection on validation could not transfer there.

## Sources
- notes/items/arxiv-org-abs-2610-34027.md: section 5; IFBench for both models, HoVer for Qwen3-8B

## History
- 2026-11-16 b63: created from the GEPA merge diagnostic
