---
name: A trained injector's bugs were small and local
kind: finding
attached_to:
  - {to: planted-ground-truth, as: evidence+}
---
A trained injector turned 3,438 programs into 12,629 bugs (3.67 per program, about 63% of samples rejected); bugs averaged 4.28 changed lines and 69.6% of failures were AssertionError, so they were local.

## Sources
- notes/items/arxiv-org-abs-2606-29088.md: MegaBugFix Sec. 3.4 and Table 2

## History
- 2026-11-17 b70: created from MegaBugFix
