---
name: Count each model request once, keeping each usage field's maximum
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
One request can appear as several transcript lines sharing a request id. Count it once; where copies differ, keep each usage field's largest value and flag it, since later streamed copies carry the final output count.

## Sources
- sources/repos/mdalexandre__claude-code-lean-agents.md: scripts/ari/evidence.py classes copies IDENTICAL, STREAM_GROWTH, ZEROED_COPY or AMBIGUOUS

## History
- 2026-11-18 b139: created from the claude-code-lean-agents repo study
