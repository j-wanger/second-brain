---
name: Run code stages before a cheap reviewer that may abstain
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Reject empty diffs and static errors the patch caused; keep a generated test only if it fails behaviorally on the unpatched repo, and reject if it fails on the patch; a cheap reviewer that may abstain takes the rest.

## Sources
- notes/items/arxiv-org-abs-2610-01023.md: Algorithm 1

## History
- 2026-11-16 b61: created from arXiv 2610.01023
