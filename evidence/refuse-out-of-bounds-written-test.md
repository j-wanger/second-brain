---
name: "Refuse a model-written test file that breaks fixed rules"
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Before running a model-written test, check by code that it is a test file inside the repo, does not overwrite a non-test file, matches a test-name pattern and stays under a byte cap; refuse it otherwise.

## Sources
- notes/items/gh-saphan-ai-proven.md: Proven internal/testrun/written.go RefuseWritten; Go only

## History
- 2026-11-16 b28: created, from Proven
