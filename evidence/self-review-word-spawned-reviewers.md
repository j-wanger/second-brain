---
name: A worker prompt's self-review became duplicate reviewer spawns on one harness
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
On a harness where workers can spawn children, 9 of 9 second-level spawns across 4 corpora were reviewers duplicating the controller's review, because "self-review" in the worker prompt was turned into a reviewer subagent.

## Sources
- sources/repos/obra__superpowers.md: docs/superpowers/specs/2026-07-30-codex-efficiency-fixes-design.md; Codex only, where children can spawn

## History
- 2026-11-18 b145: created from the superpowers repo study
