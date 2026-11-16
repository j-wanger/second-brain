---
name: Count a control as holding a rule only if it covers the whole rule
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A control holds a rule only if it covers the whole rule (same action, target, trigger condition and approver) without blocking many safe actions; added hooks count as added code, not a built-in hold.

## Sources
- notes/items/arxiv-org-abs-2608-23550.md: Section III-A/D

## History
- 2026-11-16 b33: created from When Do Not Is Not Deny
