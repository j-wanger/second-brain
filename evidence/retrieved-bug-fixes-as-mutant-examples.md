---
name: Use the nearest real bug fixes as examples for a mutant generator
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Retrieve the nearest real bug-fix pairs by embedding and give them as few-shot examples, so generated mutants resemble real slips, such as a swapped getter, rather than operator flips.

## Sources
- notes/items/arxiv-org-abs-2603-24560.md: Sec 3.3; 130,000 Java single-hunk fixes, top 6 by CodeT5 embedding distance; its extra gain shrinks once chunking is on

## History
- 2026-11-16 b67: created from SMART
