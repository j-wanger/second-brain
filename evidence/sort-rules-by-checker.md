---
name: Sort each rule by what can check it
aliases: [rule buckets, rubric compile]
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
  - {to: enforce-advice-at-action-points, as: technique}
---
Tag each instructing sentence by its checker: a linter, a script (counting, ordering, length), a model judge reading the diff, a check needing the whole repo, or none (process rules). Only judge rules cost a model call.

## Sources
- notes/items/gh-coldteadotai-abide.md: Abide compiles instruction-file rules into five buckets, each quoting the user's words and line

## History
- 2026-11-16 b5: created from Abide
