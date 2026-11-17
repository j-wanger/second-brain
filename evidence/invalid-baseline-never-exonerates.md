---
name: An invalid baseline run never clears a change
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Skip the without-change comparison run when the change edits the test configuration that run would read, and never let an invalid comparison result exonerate the change.

## Sources
- notes/items/chromium-googlesource-com-chromium-src-main-docs-infra-cq-md.md: should_skip_without_patch and summarize_test_with_patch_deapplied

## History
- 2026-11-16 b43: created from Chromium's commit-queue doc
