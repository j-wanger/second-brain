---
name: Strip code from a failure explanation before repair
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Before passing a model's failure explanation to the repair step, strip any code from it, so the feedback says what is wrong in words rather than handing over a patch.

## Sources
- notes/items/arxiv-org-abs-2306-09896.md: explain.py clean_explanation()

## History
- 2026-11-16 b49: created from Is Self-Repair a Silver Bullet
