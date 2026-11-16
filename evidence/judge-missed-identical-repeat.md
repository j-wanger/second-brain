---
name: A waste judge missed a byte-identical repeat
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
The judge missed a byte-identical 706-character repeat, so repeats are now injected mechanically. A repeat's input cost, response characters times later turns, was 88 times the output side on one benchmark.

## Sources
- notes/items/arxiv-org-abs-2611-07238.md: mechanical repeats section

## History
- 2026-11-16 b20: created from the token-waste paper
