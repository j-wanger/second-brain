---
name: One command packs a failure into a reproducible case
kind: technique
attached_to:
  - {to: bad-runs-become-regression-cases, as: technique}
---
Provide one command that packs a failure's inputs and result into a single reproducible case, ready to become a test.

## Sources
- notes/items/codeberg-org-mergiraf-mergiraf.md: mergiraf report zips Base, Left, Right and Result (src/bug_reporter.rs)

## History
- 2026-11-17 b84: created from mergiraf
