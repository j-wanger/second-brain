---
name: Replay only the grader when grading failed
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
When grading failed but the agent's work survived, replay only the grader on that work instead of re-running the agent; rerun the agent only when it never took a turn or stalled.

## Sources
- notes/items/arxiv-org-abs-2609-36730.md: outcomes.py reverify and rerun outcomes

## History
- 2026-11-16 b52: created from LibraryDesignBench
