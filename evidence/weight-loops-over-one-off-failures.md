---
name: Weight repeated error loops above one-off failures
kind: technique
attached_to:
  - {to: induce-routines-from-successes, as: technique}
---
When mining failed sessions for corrections, detect error loops and re-fetch loops (collapse command variants, count repeats) and weight them above one-off failures.

## Sources
- notes/items/gh-headroomlabs-ai-headroom.md: loops.py; the correction writer is a model and its effect is unmeasured
- sources/repos/headroomlabs-ai__headroom.md: loops.py strips pagination and integers from command signatures, counts 3 or more repeats, and weights rules by wasted tokens

## History
- 2026-11-16 b60: created from the Headroom repo study
- 2026-11-17 b130: Sources line from the headroom repo study
- 2026-11-17 f-b130: moved from error-analysis-before-evaluators to the new idea learn-the-fix-not-the-failure (verifier b130, log 17994): mining session fixes into instruction lines is not reading traces before building evaluators
