---
name: CI and the developer invoke the same named gate
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Define the pre-merge checks once as a named gate, and have CI and the developer or builder both invoke that gate, so local checks and CI cannot drift apart.

## Sources
- notes/items/gh-max-sixty-worktrunk.md: CI runs the pre-merge hook from .config/wt.toml; unmeasured

## History
- 2026-11-16 b37: created from worktrunk
