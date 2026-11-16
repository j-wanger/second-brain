---
name: A prefix cut on tool output dropped late JSON fields whole
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
---
A 6,000-character prefix slice cut 34% of 11,189 tool results over 720 runs, and every cut result was broken JSON. Fixed key order meant one late field arrived in 4.7% of calls, its neighbour in 99.3%.

## Sources
- notes/items/arxiv-org-abs-2610-36114.md: Sec. II, Table I (S1 produce to deliver); one harness, one domain

## History
- 2026-11-16 b19: created from the tool-output delivery-loss paper
