---
name: Test distilled memory against a raw-trace arm
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Ablate memory with three arms: no memory, the raw prior trajectory, and distilled memory. The raw arm tests whether distilling adds anything beyond keeping the evidence.

## Sources
- notes/items/arxiv-org-abs-2608-13867.md: Ch 2.1; proposed design, no result reported
- notes/items/arxiv-org-abs-2610-34073.md: a memory component earns its place only by beating retrieval over raw history, not only no memory (the note's reading of the paper)

## History
- 2026-11-16 b18: created from Engineering Reliable Coding Agents
- 2026-11-16 b40: Sources line from Memory Tax
