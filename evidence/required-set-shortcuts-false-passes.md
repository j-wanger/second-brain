---
name: Gate shortcuts that rebuild the required set from survivors passed wrong runs
kind: finding
attached_to:
  - {to: required-set-from-pinned-source, as: evidence+}
---
On 45 hand-written cases, 'every job always required' made 1 false pass and 5 false blocks, 'rebuilt from survivors' 12 false passes of 31, and 'unknown as inactive' 3; all 4,095 partial deletions of a 12-job run were refused.

## Sources
- notes/items/arxiv-org-abs-2610-39241.md: hand-written contracts, not natural faults

## History
- 2026-11-16 b43: created from Omission-Safe Conditional Contracts
