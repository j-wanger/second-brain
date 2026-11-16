---
name: Shape tool arguments so mistakes are hard to make
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Write tool docs like docstrings, pick formats the model writes easily (no line counting in diff headers, no code escaped inside JSON), test tools on many inputs, and shape arguments so mistakes are hard, such as requiring absolute paths.

## Sources
- notes/items/anthropic-com-engineering-building-effective-agents.md: on their SWE-bench agent, requiring absolute file paths removed a whole class of errors (observed, no numbers)

## History
- 2026-11-16 b12: created from Building effective agents
