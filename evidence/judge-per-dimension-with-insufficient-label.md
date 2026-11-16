---
name: One judge per dimension, with an insufficient-evidence label
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Give each quality dimension its own judge with a rubric, labelled examples and the labels PASS, FAIL or INSUFFICIENT_EVIDENCE; tell it to use only the supplied context, and judge faithfulness (supported by context) apart from correctness (true in the world).

## Sources
- notes/items/arize-com-resources-agent-evals-from-traces.md: Arize's tutorial, step 7; unmeasured

## History
- 2026-11-16 b15: created from Arize's agent-evals tutorial
