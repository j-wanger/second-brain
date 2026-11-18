---
name: A test fails when a rendered prompt changes without a version bump
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Give every prompt a version and record a hash of its rendered output in fixtures; a test fails when the render changes without a version bump, and reviewer-prompt changes report recall before and after on labelled fixtures, as a delta.

## Sources
- sources/repos/navels__neal.md: docs/prompt-evals.md and test/prompt-render-integrity.test.ts; recall matches by file only; unmeasured

## History
- 2026-11-18 b143: created from the neal repo study
