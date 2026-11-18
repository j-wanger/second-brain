---
name: A reviewer's read-only declaration did not carry across hosts
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
Cursor CLI 2026.10.01's loader registered default permissions for a reviewer marked readonly: true until a permissionMode field was added, and Muse 1.4.14 ignored Claude tool allowlists, so reviewers there were not read-only.

## Sources
- sources/repos/google__elephant-goldfish-model.md: docs/cursor.md and docs/muse.md; the Cursor result is offline loader parsing, not runtime enforcement; the repo requires a negative mutation probe, not a prompt

## History
- 2026-11-17 b129: created from the Elephant-Goldfish repo study
