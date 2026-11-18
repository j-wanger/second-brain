---
name: A small model judge matched fidelity but saved half the steps
kind: finding
attached_to:
  - {to: early-stop-pays-above-break-even, as: evidence+}
---
A LoRA Qwen-0.5B judge matched the classifier's fidelity in predicting run outcomes but saved about half as many steps, and it adds a forward pass at every step.

## Sources
- notes/items/arxiv-org-abs-2609-02783.md: EarlyEval, Section V-D

## History
- 2026-11-17 b77: created from EarlyEval
- 2026-11-17 b132: Sources line added from the EarlyEval repository note
- 2026-11-18 f-b132: inphotoo__earlyeval line removed (verifier b132, log 18259): the same result is counted twice
