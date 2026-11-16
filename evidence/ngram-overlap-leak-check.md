---
name: Reject context text that overlaps held-out answers
aliases: [n-gram leakage check]
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
Before any text enters the agent's context, compute token or n-gram overlap between it and the held-out answers, and reject it above a threshold.

## Sources
- notes/items/arxiv-org-abs-2410-06992.md: proposed by the note's author for learned context elements after hint text carried the answer a third of the time; not measured

## History
- 2026-11-16 b9: created from SWE-Bench+
