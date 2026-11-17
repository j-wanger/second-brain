---
name: Count dropped trace events so a clean record can say it is incomplete
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
When a tracer's buffer fills, increment a drop counter and report it with the record, so an evidence manifest with missing events says it is incomplete instead of looking clean.

## Sources
- notes/items/gh-eunomia-bpf-agentsight.md: AgentSight counts lost TLS captures in a capture_loss map and dropped process and file events when the ring buffer is full

## History
- 2026-11-17 b77: created from AgentSight
