---
name: Name each trace defect and separate root from inherited
aliases: [link statuses, transitive defects]
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Give each broken link one fixed status (outdated, predated, ambiguous, orphaned, unwanted), and report transitive defects (own links fine, coverage chain broken) apart from direct ones, so the reader fixes the root, not every parent.

## Sources
- notes/items/gh-itsallcode-openfasttrace.md: OpenFastTrace's Linker and DeepCoverageResolver

## History
- 2026-11-16 b8: created from OpenFastTrace
