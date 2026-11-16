---
name: List the files only a deleted test executes
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
Before deleting tests, use per-test coverage to list the source files only each deleted test executes, and require a named reason when one is safety-critical. It catches only sole-executor deletions.

## Sources
- notes/items/arxiv-org-abs-2502-06556.md: the note's proposal from existing per-file coverage data; inferred, unmeasured

## History
- 2026-11-16 b32: created from MultiFileTest
