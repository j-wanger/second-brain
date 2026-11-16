---
name: Model-written tests are rarely both failing and correct
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
  - {to: self-correction-needs-external-signal, as: evidence-}
---
Frontier models alone wrote tests that both expose the bug and expect the right output only about a third of the time. A model-written test is a weak outside signal unless filtered.

## Sources
- notes/items/arxiv-org-abs-2502-01619.md: UTGen/UTDebug on HumanEval and MBPP variants; the note also computes about 41% wrong expected outputs for the trained 32B model on the hard split

## History
- 2026-11-16 b13: created from UTGen/UTDebug
