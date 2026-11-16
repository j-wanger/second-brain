---
name: Accept a child only if every one-layer ablation stays protected
kind: technique
attached_to:
  - {to: gates-erode-redundant-safeguards, as: technique}
---
Accept a child only if every one-layer ablation of it stays protected. It kept every loop protected, at no cost in one environment but 0.35 clean success in another, and missed a check weakened by rewording.

## Sources
- notes/items/arxiv-org-abs-2610-38392.md: Sec. 4.7, Table 1

## History
- 2026-11-16 b19: created from the safeguard-erosion study
