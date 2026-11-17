---
name: A daily live probe asserts each harness's deny still blocks
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Each day, install every supported harness at its latest version and assert a deny appears in the hook log; a silent allow turns the run red.

## Sources
- notes/items/gh-failproofai-failproofai.md: integration-suite/, 12 tools in Docker

## History
- 2026-11-16 b45: created from the failproofai study
