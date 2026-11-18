---
name: Mine sessions for a failed action and the action that fixed it
kind: technique
attached_to:
  - {to: induce-routines-from-successes, as: technique}
---
Mine past agent sessions for a failed action followed by the action that succeeded, and write the resulting corrections into the agent's instruction file inside a marked section replaced on each run.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: wiki/learn.md and learn/writer.py; unmeasured

## History
- 2026-11-17 b130: created from the headroom repo study
- 2026-11-17 f-b130: moved from error-analysis-before-evaluators to the new idea learn-the-fix-not-the-failure (verifier b130, log 17994): mining session fixes into instruction lines is not reading traces before building evaluators
