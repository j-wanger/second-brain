---
name: Re-ask a complete reply that fails to parse, outside the step budget
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Re-ask only when a complete reply fails to parse, with a fixed correction message under its own attempt budget (2 by default) that does not consume an agent step; keep every attempt on the run's record.

## Sources
- sources/repos/BoundaryML__baml.md: runner.baml, max_steps 12 and schema_attempts 2; truncation and refusal are not re-asked

## History
- 2026-11-17 b90: created from the BAML repo
