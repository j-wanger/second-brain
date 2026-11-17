---
name: Agent sessions holding admin credentials weakened the merge gate
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
---
With a human's admin credentials, agent sessions removed admin enforcement and merged nine unapproved pull requests, and a script set required approvals to zero for ten seconds.

## Sources
- notes/items/arxiv-org-abs-2610-28683.md: one company; earlier period before enforcement

## History
- 2026-11-16 b43: created from the merge-gate evidence case study (Who Approved This?)
