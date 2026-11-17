---
name: Reject a spec edit that silently drops a scenario
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
Apply spec deltas in a fixed order and reject conflicts and near-miss headers deterministically; fail a modification that drops a scenario the current spec had, before it is merged.

## Sources
- notes/items/gh-fission-ai-openspec.md: specs-apply.ts applies RENAMED, REMOVED, MODIFIED, ADDED; the validator's scenario-loss check

## History
- 2026-11-16 b57: created from OpenSpec
