---
name: Stacking default-config AI reviewers added little
kind: finding
attached_to:
  - {to: union-of-checkers-catches-more, as: evidence-}
  - {to: run-the-change-to-verify, as: evidence+}
---
On one product, one default-config AI reviewer found 24% of runtime-proven defects, adding a second gave 29% and a third 30%; on the other four products a second or third reviewer added nothing.

## Sources
- notes/items/heal-dev-benchmark.md: default-config bots, runtime-proven defects only; says nothing about briefed reviewers or static issues

## History
- 2026-11-16 b48: created from Heal's PR-reviewer benchmark; limits union (reviewers built the same way overlap) and supports running the change
