---
name: "Restate a failed gate in structured warnings when a wrapper reports success"
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
When a tool wrapper turns a failed gate into a successful result so findings still arrive, restate the failed gate and any degraded analysis as entries in a structured warnings array on every route, never as prose that breaks parsing.

## Sources
- sources/repos/fallow-rs__fallow.md: crates/mcp/src/tools/gate_verdicts.rs; a gated and an ungated run had arrived identically (unmeasured)

## History
- 2026-11-17 b125: created from the fallow repo study
