---
name: Keep the error code and operation of the first failing line in each flake record
kind: technique
attached_to:
  - {to: fix-the-class-at-a-shared-point, as: technique}
---
Keep each flake record's error code and operation from the first failing line, so flakes sharing one cause, such as file-lock errors on rename or remove, can point to a shared helper fix rather than a per-test retry.

## Sources
- notes/items/gh-isaacs-node-graceful-fs-blob-main-polyfills-js.md: the note's proposal; inferred, lock errors may be rare

## History
- 2026-11-17 b82: created from the graceful-fs rename polyfill study
- 2026-11-27 improving-the-harness closeout: statement revised per improving-the-harness/1 (sources/owner/2026-11-27-walkthrough-improving-the-harness-1-improvement-triggers.md; review/improving-the-harness-1-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
