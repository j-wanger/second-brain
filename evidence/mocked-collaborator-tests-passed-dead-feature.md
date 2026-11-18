---
name: Tests that mocked the collaborator passed a dead feature
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
About 120 queue-level tests passed while notices were undeliverable end to end, and a feature shipped dead through 6 review rounds because its test mocked the collaborator whose behaviour it relied on.

## Sources
- sources/repos/eous__turnstone-memory.md: two incidents in one codebase

## History
- 2026-11-17 b123: created from the turnstone-memory repo study
