---
name: Fail a merge into release while agent plan files are tracked
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Let agent plan files live on integration branches only, and have CI fail any push or pull request into a release branch while plan files are still tracked, listing them for removal.

## Sources
- sources/repos/javierbrea__eslint-plugin-boundaries.md: .github/workflows/build.yml "Check that no plan is committed" step (unmeasured)

## History
- 2026-11-17 b133: created from the eslint-plugin-boundaries repo study
