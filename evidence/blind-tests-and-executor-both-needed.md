---
name: "Blind tests helped only when a script ran them"
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
On HumanEval, the test designer alone gave 64.0 pass@1 and the executor with prompt tests alone 64.6; both together gave 79.9. Released code differs from the paper.

## Sources
- notes/items/arxiv-org-abs-2312-13010.md: Table 2 ablation, GPT-3.5; released code does resample-and-vote

## History
- 2026-11-16 b55: created, from the AgentCoder paper note
