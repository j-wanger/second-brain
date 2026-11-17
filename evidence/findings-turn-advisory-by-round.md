---
name: Lower-severity review findings turn advisory in later rounds
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
In a review loop, critical findings always block; medium findings turn advisory from round 2 and high findings from round 3, so the loop ends without dropping the gravest blocks.

## Sources
- notes/items/arxiv-org-abs-2607-14890.md: Sec. 8

## History
- 2026-11-16 b65: created from the Proof-or-Stop evidence-gated loop paper
