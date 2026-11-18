---
name: Scope mutants to a diff only after checking the diff matches the tree
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
For fast feedback on a change, test only mutants whose line span meets a line the diff changed, after checking the diff's new text matches the source tree; it does not replace a full run.

## Sources
- sources/repos/sourcefrog__cargo-mutants.md: src/in_diff.rs and book/src/in-diff.md; the docs warn edits in one region can leave code elsewhere under-tested (unmeasured)

## History
- 2026-11-18 b157: created from the cargo-mutants repo study
