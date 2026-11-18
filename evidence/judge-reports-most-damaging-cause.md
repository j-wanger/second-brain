---
name: An issues judge reports the most damaging cause, not the symptom
status: dropped
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
An issues judge reports one problem per trace: the cause with its consequence, not the symptom, chosen by a fixed priority order led by wrong or unbacked answers; it may report no issue only after a four-point check.

## Sources
- sources/repos/langfuse__langfuse.md: packages/shared/src/topics/default-facets.ts; a problem fully recovered from counts only when nothing worse happened (unmeasured)

## History
- 2026-11-18 b138: created from the langfuse repo study; picks the biggest effect, where error-analysis-before-evaluators and label-first-unrecoverable-step pick the first or earliest unrecovered step
- 2026-11-18 f-b138: dropped (verifier b138, log 18848): picking the biggest-effect cause departs from error-analysis-before-evaluators, which notes the first thing that went wrong; recorded there as a bound: line
