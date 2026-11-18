---
name: "Split a batch's output budget across its elements up front"
kind: technique
attached_to:
  - {to: agent-writes-programs-over-tools, as: technique}
---
A batched tool call divides the remaining output budget evenly across its dispatches, returns each element as ok or error so one failure does not sink the batch, and caps subprocess concurrency at 4.

## Sources
- sources/repos/fallow-rs__fallow.md: docs/reference/mcp-internals.md and code_mode.rs; results applied in element order so output does not depend on finish order (unmeasured)

## History
- 2026-11-17 b125: created from the fallow repo study
