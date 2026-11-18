---
name: Treat any earlier trace event as flowing into every later call
kind: technique
attached_to:
  - {to: authorize-tool-calls-as-a-set, as: technique}
---
Write a flow rule over a trace as plain ordering, not taint tracking: every event gets an edge from all earlier events, so any earlier tool output counts as flowing into any later call.

## Sources
- sources/repos/invariantlabs-ai__invariant.md: analyzer/runtime/input.py; over-approximates real data flow, so it errs toward blocking

## History
- 2026-11-17 b132: created from the Invariant Guardrails repository
