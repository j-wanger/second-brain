---
name: Fix each failure type with the cheapest harness component
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Map each failure type to the cheapest component: bounded fallback for tool errors, script for repeated mechanical work, on-demand skill for a narrow procedure, short prose otherwise. Add a hard guard only after repeated evidence that prose was ignored.

## Sources
- notes/items/gh-google-research-harness2.md: Harness2 proposer prompt; an unmeasured design rule

## History
- 2026-11-16 b31: created from the Harness2 repo
