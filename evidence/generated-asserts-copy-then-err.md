---
name: Model-written asserts copy prompt examples first and err after
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
In a code cascade gated on model-written tests, the first assert lines were often copied from prompt examples and errors appeared in lines three and four; without prompt examples, weaker model families needed a lower acceptance threshold.

## Sources
- notes/items/arxiv-org-abs-2405-15842.md: model cascading for code, Sec. 5.3; a qualitative observation, no error counts given

## History
- 2026-11-17 f-b72: created (verifier b72, missed item): the extracted observation was never resolved
