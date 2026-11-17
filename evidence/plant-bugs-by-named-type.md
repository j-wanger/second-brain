---
name: Plant each bug by named type, then filter
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Plant bugs with one model call per piece of code and named bug type; keep a variant only if it fails at least one test, carries no comment hint, and its explanation matches the requested type.

## Sources
- notes/items/arxiv-org-abs-2401-04621.md: DebugBench Sec. 2.4 and Appendix A; the type match is checked by a model judge

## History
- 2026-11-16 b70: created from DebugBench
