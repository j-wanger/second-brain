---
name: A property-test agent that ran its tests covered more than a docs-only writer
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
An agent that read the code and ran its property tests covered more branches than a docs-only writer that never ran them on 7 of 10 targets (Opus 5) and 10 of 10 (GLM-5.3-Flash); true positives were 30% against 13%.

## Sources
- notes/items/arxiv-org-abs-2610-34487.md: RQ1 and RQ2; true-positive samples of 30 failures each, which the authors say cannot separate the tools; one run per configuration

## History
- 2026-11-16 b56: created from the property-test writers study
