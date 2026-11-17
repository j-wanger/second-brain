---
name: Do not count a sentence copied from the input as self-generated
kind: technique
attached_to:
  - {to: write-provenance-gate, as: technique}
---
Before counting a summary sentence as the model's own, exclude it when 0.6 or more of its words fall inside 8-word sequences copied from the prompt or tool outputs.

## Sources
- sources/repos/Chuw1__handoff-audit.md: copied_from_input in the repo

## History
- 2026-11-17 b90: created from the handoff-audit repo
