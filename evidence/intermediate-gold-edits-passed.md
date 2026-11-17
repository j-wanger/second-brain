---
name: Re-submitting an intermediate edit that matched the reference passed
kind: finding
attached_to:
  - {to: freeze-accepted-stages, as: evidence+}
---
In 5 failed runs an intermediate edit was identical to the reference patch; re-submitted, all 5 passed. An existence proof that keeping a good intermediate state could recover failures, not a measured gain.

## Sources
- notes/items/arxiv-org-abs-2603-24631.md: Section 4.3, A.21; the ceiling is at most 30 of 97 cases

## History
- 2026-11-16 b54: created from TRAJEVAL
