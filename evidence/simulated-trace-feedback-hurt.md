---
name: Model-simulated execution traces hurt some models' repair
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
Feedback from a model-simulated line-by-line execution trace, not a real one, helped some models and hurt others: one model's TransCoder accuracy fell from 92.5 to 87.9.

## Sources
- notes/items/arxiv-org-abs-2304-05128.md: trace is simulated by the model

## History
- 2026-11-16 b49: created from Self-Debugging
