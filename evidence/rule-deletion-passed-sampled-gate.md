---
name: An inherited rule deletion passed a sampled no-harm check
kind: finding
attached_to:
  - {to: score-each-demand, as: evidence+}
---
A compression candidate deleted a rule; a descendant inherited the deletion and passed, because the sampled no-harm batch never exercised the rule and a text-coverage model judge accepted a duplicate. Compliance had fallen from 0.90 to 0.00.

## Sources
- notes/items/arxiv-org-abs-2610-31972.md: Appendix B near-miss; one case in one company's agent

## History
- 2026-11-16 b19: created from the reproducible offline eval paper
