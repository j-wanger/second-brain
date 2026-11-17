---
name: Stop gate fails on an unrun flow or weakened assertions
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
At the agent's stop hook, fail when a changed file's flow lacks a passing run, or when assertions were weakened or deleted since the last pass. Nothing checked is a distinct exit, not a failure.

## Sources
- notes/items/gh-reticlehq-reticle.md: reticle gate --hook in docs/cli/gate.mdx, exit 2 for nothing checked; unmeasured

## History
- 2026-11-16 b47: created from the Reticle study
