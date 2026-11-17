---
name: Select candidates by code rules and record a reason string
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
Make selection among candidates mostly code: reviewer-approved first, then majority vote among regression-passing ones, with a model only to break ties, and record a fixed reason string for each selection.

## Sources
- notes/items/arxiv-org-abs-2408-02232.md: inference.py select_patch
- notes/items/gh-autocoderoversg-auto-code-rover.md: select_patch order reviewer-approved, regression pass, majority vote, then a model selector; reasons such as majority,none-pass-regression
- sources/repos/AutoCodeRoverSG__auto-code-rover.md: the model selector is first asked to analyze the root cause; the whole pipeline reruns up to 3 times across models

## History
- 2026-11-16 b49: created from SpecRover
- 2026-11-16 b53: Sources line from the AutoCodeRover repo
- 2026-11-17 b88: Sources line from the AutoCodeRover repo copy; statement unchanged
