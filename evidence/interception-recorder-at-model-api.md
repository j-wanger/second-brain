---
name: Record model traffic in an interception server out of the agent's reach
kind: technique
attached_to:
  - {to: records-out-of-the-agents-reach, as: technique}
---
Put a trusted interception server between harness and model API, outside the agent's reach, append-only, recording streamed chunks and failing closed. It proves model I/O was not altered, not that tool calls ran as reported.

## Sources
- notes/items/arxiv-org-abs-2609-30266.md: Section 4 mitigation; the authors state the limit

## History
- 2026-11-16 b63: created from the trace-tampering paper
