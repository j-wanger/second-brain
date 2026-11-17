---
name: Narrow later review rounds to reviewers that found something
kind: technique
attached_to:
  - {to: scope-model-reviewer-to-narrow-checks, as: technique}
---
Pick the reviewer roster once per loop; in later rounds run only the reviewers that reported a finding last round, and if none did, re-run the original pick rather than reviewing nothing.

## Sources
- sources/repos/VirtusLab__orca.md: ReviewerSelector.scala (unmeasured)

## History
- 2026-11-17 b108: created from the Orca repo
