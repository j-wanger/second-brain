---
name: Keep the error code and operation of the first failing line in each flake record
kind: technique
attached_to:
  - {to: fix-the-class-at-a-shared-point, as: technique}
---
Make each flake record keep the error code and the operation from the first failing line, so flakes sharing one cause, such as file-lock errors on rename or remove, point at a shared helper fix instead of a per-test retry.

## Sources
- notes/items/gh-isaacs-node-graceful-fs-blob-main-polyfills-js.md: the note's proposal; inferred, lock errors may be rare

## History
- 2026-11-17 b82: created from the graceful-fs rename polyfill study
