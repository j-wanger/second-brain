---
name: Freeze a delivery by digest and rehash it at grading
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
At freeze, copy the snapshot, recompute a tree digest and refuse on mismatch, strip write bits and write a manifest. At grading, rehash the frozen bytes and reject symlinks that escape the tree.

## Sources
- notes/items/arxiv-org-abs-2610-13361.md: freeze() in dev_lifecycle_shared.py and frozen_identity_errors()

## History
- 2026-11-16 b52: created from AgentSWE
