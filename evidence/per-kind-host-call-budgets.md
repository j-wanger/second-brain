---
name: "Budget an agent program's host calls by kind and cap its trace"
kind: technique
attached_to:
  - {to: agent-writes-programs-over-tools, as: technique}
---
When an agent's snippet calls tools, budget dispatches and refused calls separately (8 each); cache hits spend nothing but still appear in the trace, which is capped at 64 entries with an omitted count.

## Sources
- sources/repos/fallow-rs__fallow.md: crates/mcp/src/tools/code_mode.rs; without the trace cap a loop over one cached call grows the response while every limit reports respected (unmeasured)

## History
- 2026-11-17 b125: created from the fallow repo study
