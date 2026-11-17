---
name: Parallel agents declared the whole task done without checks
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
In 1,062 concurrent sub-agent trajectories, 18 failures were agents declaring the whole task complete without verification, and 2 had no agent that assembled the parts.

## Sources
- notes/items/arxiv-org-abs-2610-10263.md: Unverified Global Completion (18) and No Assembly Owner (2) classes

## History
- 2026-11-16 b43: created from the dynamic-concurrency study
