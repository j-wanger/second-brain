---
name: Prove eval-arm isolation with a canary line before each eval
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Before every eval, the agent in each arm must quote a random line only its own skill copy holds, and with no skill it must answer NO-SKILL, so no installed copy leaks into an arm.

## Sources
- notes/items/gh-nicobailon-skill-diet.md: calibrate() in eval.mjs, three runs; with a pinned model, the served model must match
- sources/repos/nicobailon__skill-diet.md: eval.mjs and README; a third calibration run must execute a shell command, and a broken adapter stops the eval

## History
- 2026-11-16 b37: created from skill-diet
- 2026-11-18 b144: Sources line from the skill-diet repo
