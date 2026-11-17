---
name: Log per call whether a conditional policy fired
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
For each tool call, log the raw output size and whether a conditional policy (such as a truncation cap) actually fired, so a null result can tell an unused mechanism from a useless one.

## Sources
- notes/items/arxiv-org-abs-2609-11987.md: the paper's recommendation after its failed cap probe
- notes/items/neurips-cc-virtual-2026-169590.md: the note's design rule: a memory gate logs its reject rate, so a null can show whether the gate does anything

## History
- 2026-11-16 b18: created from Harness or Model?
