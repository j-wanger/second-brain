---
name: Detect compaction from a drop in input tokens
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Flag a compaction in a trace wherever a step's input tokens fall below (1 - 0.20) of the previous step's, so compactions show in logs that carry no harness event for them.

## Sources
- sources/repos/aisa-group__compaction.md: trace reader for OpenCode runs (unmeasured)

## History
- 2026-11-17 b111: created from the aisa-group compaction fork repo study
