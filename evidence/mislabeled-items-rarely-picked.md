---
name: Adaptive selection almost never picked mislabeled items
kind: finding
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: evidence+}
---
Mislabeled MMLU items were picked 0.01 times per run by information-based adaptive selection against 0.75 by random sampling, because they get low or negative discrimination.

## Sources
- notes/items/arxiv-org-abs-2509-11106.md: Fluid Benchmarking, section 5

## History
- 2026-11-17 b79: created from Fluid Benchmarking; selecting on item information drops noisy items, one way the idea raises the ratio
