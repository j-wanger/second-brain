---
name: Few security rules in agent instruction files have a built-in control
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
Of 870 security rules in public agent instruction files, a built-in control could bind 16.6% by classifier, 14.3% by one loose human, and 4.4% [2.6, 6.7] under adjudicated strict match: 84-96% have no built-in control.

## Sources
- notes/items/arxiv-org-abs-2608-23550.md: When Do Not Is Not Deny; does not test runtime enforcement or whether prose changes behaviour; extraction recall 66%

## History
- 2026-11-16 b33: created from When Do Not Is Not Deny
