---
name: Count files re-read after compaction that were read before it
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
As a secondary cost of compaction, count redo reads: files the agent reads after the boundary that it had already read, or named in a command, before it.

## Sources
- sources/repos/cai-jianfeng__compact-bench.md: harness/e1_runner.py; unmeasured in this repo

## History
- 2026-11-17 b117: created from the compact-bench repo
