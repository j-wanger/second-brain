---
name: A lenient parser returns flags naming each fix it applied
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
A lenient parser records each fix it applied as a named flag with a cost, keeps the lowest-cost reading, and returns the flags with the value so they can be logged and leniency audited.

## Sources
- notes/items/boundaryml-com-blog-schema-aligned-parsing.md: deserialize_flags.rs and score.rs, about 30 flag kinds with hand-set costs of no stated provenance

## History
- 2026-11-16 b34: created from the schema-aligned parsing study
