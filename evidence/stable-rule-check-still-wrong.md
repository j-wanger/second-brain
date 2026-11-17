---
name: A perfectly stable rule check matched human labels 44% of the time
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
A deterministic rule for whether a change shipped a test flipped on 0% of identical reruns yet agreed with adjudicated labels 44% of the time: stability did not make it valid.

## Sources
- notes/items/arxiv-org-abs-2610-29143.md: Section 5 and the package code; its leniencies (any test in the diff, one stem match) inferred to inflate matches; the rule audit's gold set was 7 model-drafted rows

## History
- 2026-11-16 b65: created from the VeeReview build-verify pairs paper
