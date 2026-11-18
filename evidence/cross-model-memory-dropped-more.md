---
name: Memory built by one model and read by another lost more than raw retrieval
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
When memory was built with one model and read by another, accuracy dropped more than raw retrieval's did under the same swap.

## Sources
- notes/items/arxiv-org-abs-2610-34073.md: Sec. 4.4
- conflicts with: self-made-memory-transferred-across-families

## History
- 2026-11-16 b40: created from Memory Tax
- 2026-11-17 b132: conflicts line added for self-made-memory-transferred-across-families (DAEDALUS)
