---
name: Trace every asserted figure to a tool result the agent received
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Check that every money figure the agent asserts is a tool-returned value, an integer multiple, a subset-sum or a standard tax on them; flag it where it first appears. No ground truth is needed; other legitimate operations may be false-flagged.

## Sources
- sources/repos/sunnydubey1111__agent-trajectory-sentinel.md: derail/monitor/grounding_verify.py; the contract is deliberately narrow

## History
- 2026-11-18 b158: created from the agent-trajectory-sentinel repo study
