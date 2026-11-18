---
name: Each agent stage starts on a person's label and takes the last stage's record as contract
kind: technique
attached_to:
  - {to: freeze-accepted-stages, as: technique}
---
Run bug handling as assess, fix and test agent stages, each started by a maintainer's label; the fix stage takes the bot-authored assessment as its contract, runs read-only, opens at most one draft PR, and stops on a wrong assessment.

## Sources
- sources/repos/github__spec-kit.md: .github/workflows/bug-fix.md; read, not run

## History
- 2026-11-17 b128: created from the Spec Kit repo study
