---
name: The verifier's gain came from separate context, not another provider
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
A verifier from another provider scored 85.1%, below a same-model verifier (13 to 0, p = 0.0005); provider and capability are confounded. The observed failure was incomplete self-evidence; shared misreading and gamed tests did not appear.

## Sources
- notes/items/arxiv-org-abs-2610-28667.md: one confounded pair; the other model wrote 4.4 times fewer tests on a prompt tuned for the builder's model

## History
- 2026-11-16 b27: created from the independent verifier study
