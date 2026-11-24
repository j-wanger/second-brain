---
name: Hard-coded artifact patterns in a skill overrode a custom schema's instructions
kind: finding
attached_to:
  - {to: state-precedence-between-instruction-files, as: evidence+}
---
A skill prompt embedding one-line patterns for familiar artifact names led agents to follow those shortcuts instead of a custom schema's instruction field whenever the schema reused the names; the templates now state the instruction field is authoritative.

## Sources
- sources/repos/Fission-AI__OpenSpec.md: CHANGELOG; one reported issue, no count of affected runs (the case to avoid)

## History
- 2026-11-23 b180: created from the OpenSpec repo study (removal lens, note item 25)
