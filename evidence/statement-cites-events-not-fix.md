---
name: Write the task statement from the conversation; use the fix only to confirm
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
Write each requirement of a task statement from the conversation, citing its event IDs; use the reference fix only to confirm what was done, so the statement does not leak the implementation.

## Sources
- notes/items/arxiv-org-abs-2611-02440.md: Sec. 3.3; an independent validator checks fidelity and openness

## History
- 2026-11-16 b27: created from SessionFarmer
