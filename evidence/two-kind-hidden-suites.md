---
name: Split hidden tests into repeated-feature and composed-feature suites
kind: technique
attached_to:
  - {to: refine-to-green-overfits, as: technique}
---
Keep two hidden suites: one repeats the visible features with new inputs, catching memorised inputs; one composes features, catching feature isolation. Report each one's gap against the visible pass rate.

## Sources
- notes/items/arxiv-org-abs-2605-21384.md: SpecBench tests/id_private and tests/private beside tests/public; the paper describes only the composition suite

## History
- 2026-11-16 b13: created from SpecBench
