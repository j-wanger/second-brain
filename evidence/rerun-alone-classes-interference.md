---
name: Rerun a failed file alone to class it as interference
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
A test file that fails in the parallel batch and then passes when run alone is reported as a parallel-mode flake, a cause class of its own; timing-sensitive files carry a run-alone header.

## Sources
- notes/items/gh-oven-sh-bun-blob-main-scripts-runner-node-ts.md: Bun's runner (read in code); the note's fix lane would rerun each top flaky file alone

## History
- 2026-11-16 b46: created from Bun's runner script
