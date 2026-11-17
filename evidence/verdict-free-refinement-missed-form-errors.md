---
name: Refinement without verdicts missed errors that leave clean trajectories
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
Refinement without pass/fail verdicts scored 0.477 against 0.611 with verdicts (0.390 initial) for a model whose errors were mostly answer form, which leaves clean trajectories. For another model it scored 0.634 against 0.651 at about a quarter of the cost.

## Sources
- sources/repos/Infini-AI-Lab__hermit.md: docs/methods/continual_harness.md, OfficeQA 172 questions as one stream, one run per configuration; paired gaps −13.4 [−20.3, −6.4] and −1.7 [−7.6, +4.1]

## History
- 2026-11-17 b96: created from the Hermit repo's Continual Harness notes
