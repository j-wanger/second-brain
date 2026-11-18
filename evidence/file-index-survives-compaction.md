---
name: Keep an index of touched files through compaction
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
When a session passes 500 messages, keep the first message and the last 50 verbatim and replace the middle with a summary plus an index of files touched and the operations on each, so file awareness survives.

## Sources
- sources/repos/opendev-to__opendev.md: compaction/mod.rs, summary.rs and artifacts.rs (unmeasured)

## History
- 2026-11-18 b147: created from the OpenDev repo study
