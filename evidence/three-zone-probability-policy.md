---
name: Read a judge's probability in three zones, the middle as unsure
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Act on a judge model's probability in three zones: at least 0.8 is yes, at most 0.2 is no, and the middle is unsure, which falls to the default behaviour.

## Sources
- notes/items/gh-qybaihe-mu.md: src/policy.ts
- sources/repos/qybaihe__mu.md: packages/kyrn-judge/src/policy.ts; default thresholds 0.2 and 0.8, so only a confident wrong reading can cause harm

## History
- 2026-11-16 b38: created from mu
- 2026-11-18 b151: Sources line from the mu repo study; statement unchanged
