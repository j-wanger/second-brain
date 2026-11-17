---
name: Filtered model-planted bugs were mostly valid and realistic
kind: finding
attached_to:
  - {to: planted-ground-truth, as: evidence+}
---
Of 3,000 GPT-4-planted bug variants, 79.2% passed automatic filters; programmers checking 180 found 97.4% valid bugs, 93.2% realistic, and 92.1% passing all three checks.

## Sources
- notes/items/arxiv-org-abs-2401-04621.md: DebugBench Table 3; human check on a sample of 180
- conflicts with: injected-bug-sets-half-unparsable

## History
- 2026-11-16 b70: created from DebugBench
