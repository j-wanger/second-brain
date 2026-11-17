---
name: "A code-blind test designer wrote more accurate tests than the coder"
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
Tests from a separate designer that never saw the code were 87.8% accurate against the reference, against 61.0% when the same agent wrote code then tests; line coverage 87.5% against 72.5%.

## Sources
- notes/items/arxiv-org-abs-2312-13010.md: Table 6, GPT-3.5, HumanEval/MBPP with likely contamination

## History
- 2026-11-16 b55: created, from the AgentCoder paper note
