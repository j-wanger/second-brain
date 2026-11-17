---
name: A simulated user answers only from the hidden spec
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
Give a simulated user the full spec and have it answer only from that text, say it lacks the information otherwise, and stop after 3 turns.

## Sources
- notes/items/arxiv-org-abs-2502-13069.md: FakeUser class
- notes/items/arxiv-org-abs-2602-10525.md: LHAW ask_user tool backed by a model holding the full prompt and removed values, answering only about the removed segments (no turn cap stated)

## History
- 2026-11-16 b49: created from Ambig-SWE
