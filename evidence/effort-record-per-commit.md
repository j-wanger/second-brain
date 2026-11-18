---
name: Store each commit's agent effort beside its record
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
With each commit's stored agent conversation, record the effort that produced it: turns, and input, output, cache-creation and cache-read tokens taken from the transcript, so each change's cost can be read beside the change.

## Sources
- sources/repos/re-cinq__shift-log.md: cmd/store.go fills an Effort record from the transcript's usage; per commit, not per call, and no model name (read in code; unmeasured)

## History
- 2026-11-18 b152: created from the shift-log repo study
