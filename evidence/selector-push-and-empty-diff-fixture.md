---
name: Test a change-based selector on a push event and an empty diff
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Give a change-based test selector a two-case fixture: run it on a push-to-main event and on an empty diff, and assert the outcome is not an empty, green run.

## Sources
- notes/items/gh-zed-industries-zed-pull-26551.md: proposed by the note; it would have caught both Zed bugs (inferred, not run)

## History
- 2026-11-16 b64: created from the Zed CI refactor pull request study
