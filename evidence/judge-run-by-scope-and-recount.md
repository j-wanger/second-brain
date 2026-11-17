---
name: A code judge fails out-of-scope edits and recomputes expected counts
kind: technique
attached_to:
  - {to: flag-unrequested-changes, as: technique}
---
A deterministic run judge fails a run on any forbidden or out-of-scope file edit, a failing test command or a missing answer pattern, and checks a reported count against one recomputed from the fresh workdir.

## Sources
- sources/repos/PointFiveLabs__ai-efficiency-benchmark.md: runner.py judge returning forbidden_file_changed, out_of_scope_edit and dynamic_count_missing

## History
- 2026-11-17 b102: created from the PointFive context-optimization benchmark
