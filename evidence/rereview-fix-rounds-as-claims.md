---
name: Re-review treats a fix round's code and tests as claims
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
After an automated fix round, the re-reviewer treats prior findings, fix summaries and tests added in the same round as claims to verify against current code, and may file one finding recommending reverting an over-built round to the minimal fix.

## Sources
- sources/repos/kunchenguid__no-mistakes.md: internal/pipeline/steps/review.go prompt (unmeasured)

## History
- 2026-11-18 b136: created from the no-mistakes repo study
