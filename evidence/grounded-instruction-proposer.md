---
name: "Ground the instruction proposer in data, program and scored history"
kind: technique
attached_to:
  - {to: split-proposal-from-credit, as: technique}
---
Give the model that proposes instructions a dataset summary, a program summary, bootstrapped demos, past scored instructions and a randomly chosen style tip.

## Sources
- notes/items/arxiv-org-abs-2406-11695.md: Section 3.1, Appendix C, grounded_proposer.py

## History
- 2026-11-16 b55: created, from the MIPRO paper note
