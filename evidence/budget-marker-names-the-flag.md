---
name: Elided output says how much was shown and the budget that shows all
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Give an agent-facing command a soft output budget (30 lines by default) and replace what it elides with a marker giving lines shown, the total, and the exact budget value that would show everything.

## Sources
- sources/repos/BoundaryML__baml.md: describe_command.rs; the skill tells agents the CLI is the documentation

## History
- 2026-11-17 b90: created from the BAML repo
