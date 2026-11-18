---
name: Mirror the one writable task store as read-only files
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Keep shared task state in one store that alone accepts writes; mirror it read-only as one JSON file per task plus an index and audit log, written by temp file and rename, for agents to read with ls and cat.

## Sources
- sources/repos/cooperbench__CooperBench.md: team_harness/fs_mirror.py; unmeasured

## History
- 2026-11-17 b120: created from the CooperBench repo study
