---
name: Rerun only CI checks the provider itself cancelled
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Classify a failed CI check from the provider's reported status, never log text: a check the provider cancelled gets a small rerun budget before any agent fix round, and an unknown or unreported state never earns a rerun.

## Sources
- sources/repos/kunchenguid__no-mistakes.md: ci_transient.go and the auto-fix docs: a fix agent sent a provider failure edits code that was never broken (unmeasured)

## History
- 2026-11-18 b136: created from the no-mistakes repo study
