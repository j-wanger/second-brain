---
name: Check 'tests ran' apart from 'nothing failed'
kind: technique
attached_to:
  - {to: obligations-before-prohibitions, as: technique}
---
Keep two claims apart: a run conforms when every required group passed or was inactive, while 'tests ran' also needs at least one active job that really ran; an all-skipped run can conform but fail 'tests ran'.

## Sources
- notes/items/arxiv-org-abs-2610-39241.md: section 3.3

## History
- 2026-11-16 b43: created from Omission-Safe Conditional Contracts
