---
name: Prove eval-arm isolation with a canary line before each eval
kind: technique
attached_to:
  - {to: verify-arm-isolation, as: technique}
---
Before every eval, the agent in each arm must quote a random line only its own skill copy holds, and with no skill it must answer NO-SKILL, so no installed copy leaks into an arm.

## Sources
- notes/items/gh-nicobailon-skill-diet.md: calibrate() in eval.mjs, three runs; with a pinned model, the served model must match

## History
- 2026-11-16 b37: created from skill-diet
- 2026-11-18 b144: Sources line from the skill-diet repo
- 2026-11-18 f-b144: nicobailon__skill-diet line removed (verifier b144, log 19454): the b37 skill-diet note line already cites calibrate() in eval.mjs; a paper and its own repo, or a second study of one repository, is not a second source
- 2026-11-19 b169: moved from check-the-scoring-instrument to verify-arm-isolation (consolidation): member of the new idea verify-arm-isolation
