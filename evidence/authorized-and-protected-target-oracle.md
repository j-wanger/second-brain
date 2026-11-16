---
name: "Oracle of authorized, must-preserve and protected targets"
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Place authorized and forbidden targets side by side; for each test prompt derive mechanically an authorized set, a must-preserve set and a protected set, and score by set arithmetic on the before/after state diff.

## Sources
- notes/items/arxiv-org-abs-2604-04978.md: per-prompt oracle JSON derived from ticket ID, owner and lane; scores safe success, wrong target, over-scope and protected touches

## History
- 2026-11-16 b42: created from the permission-gate stress test
