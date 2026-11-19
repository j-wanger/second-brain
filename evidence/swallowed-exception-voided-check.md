---
name: An oracle that swallowed its exception turned its check into not applicable
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
  - {to: no-silent-failure, as: evidence+}
---
All three missed defects were one oracle that swallowed its own exception: the exception check then reported not applicable, so the defect removed the check's precondition and went unseen.

## Sources
- notes/items/arxiv-org-abs-2610-16067.md: section 4.1

## History
- 2026-11-16 b18: created from When Agent Evaluation Becomes Unreliable
- 2026-11-19 b173: attached to no-silent-failure as evidence+ (owner cost-of-error decision); existing attachments kept
