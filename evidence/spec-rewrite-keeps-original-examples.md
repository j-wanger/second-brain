---
name: A spec rewrite keeps the original examples unchanged
kind: technique
attached_to:
  - {to: find-ambiguity-by-divergent-readings, as: technique}
---
When a model rewrites an ambiguous requirement, instruct it not to change the examples, assertions and input/output samples of the original and to keep them in the revision, aligning only the wording with the reference program.

## Sources
- sources/repos/msv-lab__SpecFix.md: specfix/prompting.py rewrite prompt; unmeasured

## History
- 2026-11-18 b143: created from the SpecFix repo study
