---
name: Remove gate-rejected calls before the grader replays a run
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
When the grader replays a run's calls to compute its final state, remove the calls a gate rejected first, so a gated run is not graded on an ungated replay.

## Sources
- notes/items/arxiv-org-abs-2607-07405.md: src/eval/gates_runtime.py, a second monkeypatch

## History
- 2026-11-16 b33: created from Reason Less, Verify More
