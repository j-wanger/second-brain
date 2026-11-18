---
name: File a missing-test finding only with the regression it would catch
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
A verification-gap reviewer files a missing-test finding only when it can name a specific regression the test would catch; source-text, no-throw, snapshot-only, mock-call and mocked-integration tests do not count as coverage.

## Sources
- sources/repos/bmad-code-org__BMAD-METHOD.md: BMAD-METHOD bmad-build-auto verification-gap.md; unmeasured

## History
- 2026-11-17 b117: created from the BMAD-METHOD repo study
