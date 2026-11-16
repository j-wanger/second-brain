---
name: Truncation broke every over-budget result yet went unnoticed
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
---
Replaying 864 stored results, every over-budget result broke under a prefix cut and none under a row-aware cut; only 2.5% of calls were affected, which is why it went unnoticed.

## Sources
- notes/items/arxiv-org-abs-2610-36114.md: Sec. III-B model-free replay

## History
- 2026-11-16 b19: created from the tool-output delivery-loss paper
