---
name: An isolated intent-only tester raised evolved skills' pass rate
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
---
Over 5 runs with one model, skills evolved with an isolated intent-only tester passed 71.1%, human-written skills 53.5% and no skill 30.6%; with only the hidden pass/fail bit, 41.1%. The score is not held out.

## Sources
- notes/items/arxiv-org-abs-2604-01687.md: CoEvoSkills Sec. 4, Opus 4.6; background docs alone gave 42.4%; up to 5 pass/fail queries reach the scoring tests and evolution stops at reward 1.0 on the same verifier (inferred from the README)

## History
- 2026-11-16 b51: created from CoEvoSkills
- 2026-11-16 f-b51: attachment to checker-sees-intent-not-code removed (verifier b51, log 7663): the ablation removes the tester entirely, so no arm compares intent with code-shaped checking
