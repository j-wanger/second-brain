---
name: Evaluate a skill edit against before, after and no-skill arms
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Run before, after and no-skill versions on 10-15 tasks from real session logs, 3 runs each; fail on a task only the old version passed, a drop over 2 standard errors, or under half of runs opening the skill.

## Sources
- notes/items/gh-nicobailon-skill-diet.md: scripts/eval.mjs; scoring is regex on the answer and executed commands plus an optional end-state check

## History
- 2026-11-16 b37: created from skill-diet
- 2026-11-18 b144: Sources line from the skill-diet repo
- 2026-11-18 f-b144: nicobailon__skill-diet line removed (verifier b144, log 19453): the b37 skill-diet note line already cites scripts/eval.mjs; a paper and its own repo, or a second study of one repository, is not a second source
