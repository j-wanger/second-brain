---
name: Price loaded guidance by diffing against a run in an empty workspace
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Measure what loaded guidance costs on every call as the first-call prompt with it minus a free run's, with the free run in a directory with no instruction file above it, since hosts load those from parent folders.

## Sources
- sources/repos/intel__dokimi.md: docs/context-window.md

## History
- 2026-11-17 b132: created from the dokimi repository
