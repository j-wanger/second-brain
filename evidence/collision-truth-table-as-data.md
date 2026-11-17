---
name: Validate a collision instance with a truth table stored as data
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Admit a conflicting-change instance only if: the base fails both test sets, each reference patch passes its own, concatenating and git-merging the patches fail the combined suite, and the hand reconciliation passes it.

## Sources
- notes/items/arxiv-org-abs-2611-00314.md: verify/contradictory/spec.py, seven checks in 25 lines

## History
- 2026-11-16 b52: created from ParallACT
