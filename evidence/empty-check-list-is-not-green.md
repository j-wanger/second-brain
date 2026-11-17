---
name: An empty CI check list is never green
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
A merge gate requires at least one CI check, every check passing or skipping, and at least one passing; an empty check list blocks the merge.

## Sources
- notes/items/gh-sisyphuslabs-dori-superagent.md: gateRefusal() with gh pr checks; unmeasured

## History
- 2026-11-16 b47: created from the dori-superagent study
