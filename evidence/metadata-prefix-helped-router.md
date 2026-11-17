---
name: Task metadata was the router's largest gain
kind: finding
attached_to:
  - {to: match-compute-to-difficulty, as: evidence+}
---
In a recovery router's ablation, adding a metadata prefix (source, difficulty, algorithm tag) gave the largest gain, from 0.656 to 0.697.

## Sources
- notes/items/arxiv-org-abs-2607-19338.md: CodeRescue ablation; withdrawn at the company's request; code departs from the paper (escalate context, calibration margin); n=360, single-shot function-level code

## History
- 2026-11-16 b51: created from CodeRescue
