---
name: "A human audit agreed with 44 of 50 model-judge action labels"
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A model judge labelled 253 state-changing actions; a human checking 50 labels agreed on 44 (kappa 0.82). A mechanical oracle existed but was not run at action level, so no code-versus-judge comparison exists.

## Sources
- notes/items/arxiv-org-abs-2604-04978.md: judge code not released; one human audit of 50 labels

## History
- 2026-11-16 b42: created from the permission-gate stress test
- 2026-11-16 f-b42: statement limited to what was measured and moved from deterministic-baseline-first to check-the-scoring-instrument (verifier b42, log 5869): no deterministic scorer was run, so nothing shows code beating the judge; the verifier's Implementations line on deterministic-baseline-first does not fit its 250-word cap
