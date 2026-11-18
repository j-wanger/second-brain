---
name: Evaluate a skill edit against before, after and no-skill arms
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Run before, after and no-skill versions on 10-15 tasks from real session logs, 3 runs each; fail on a task only the old version passed, a drop over 2 standard errors, or under half of runs opening the skill.

## Sources
- notes/items/gh-nicobailon-skill-diet.md: scripts/eval.mjs; scoring is regex on the answer and executed commands plus an optional end-state check
- sources/repos/nicobailon__skill-diet.md: scripts/eval.mjs; the under-half warning says scores then mostly measure the tool's own text

## History
- 2026-11-16 b37: created from skill-diet
- 2026-11-18 b144: Sources line from the skill-diet repo
