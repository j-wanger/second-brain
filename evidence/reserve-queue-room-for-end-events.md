---
name: Reserve queue room for a run's end events
kind: technique
attached_to:
  - {to: bound-durable-records, as: technique}
---
Admit hook events in lifecycle order through a size-capped queue that reserves capacity for terminal transitions (stop, session end), so high-volume tool telemetry cannot crowd out the record that a run finished.

## Sources
- notes/items/gh-manaflow-ai-cmux.md: per socket and surface, ordered admission, capped payload and environment size, allowlisted environment keys, reserved room for stop and session-end

## History
- 2026-11-17 b85: created from cmux
