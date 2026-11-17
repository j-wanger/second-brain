---
name: Log per call whether a conditional policy fired
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
For each tool call, log the raw output size and whether a conditional policy (such as a truncation cap) actually fired, so a null result can tell an unused mechanism from a useless one.

## Sources
- notes/items/arxiv-org-abs-2609-11987.md: the paper's recommendation after its failed cap probe

## History
- 2026-11-16 b18: created from Harness or Model?
- 2026-11-16 f-b62: memory-gate Sources line removed (verifier b62, log 9626): a memory gate's reject rate shares the topic but the source does not support logging raw output size and policy firing per tool call; moved to reading-is-a-stage as an Implementations line
