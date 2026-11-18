---
name: About one in eight released benchmark items could not grade
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
  - {to: measure-checker-on-a-panel, as: evidence+}
---
After publication, 24 of 199 features failed "tests fail on base, pass on gold"; one passed 6/6 on an untouched tree, so it scored for any submission, and 19 more failed once a sibling's gold was present.

## Sources
- notes/items/arxiv-org-abs-2601-13295.md: CooperBench CHANGELOG.md; none of this was visible from reading the specs
- notes/items/gh-cooperbench-cooperbench.md: check_gradeable.py docstring records the feature whose tests passed 6/6 on an untouched tree
- sources/repos/cooperbench__CooperBench.md: the deeper repo study: CHANGELOG lists the causes (runner never invoking the tests, dependency drift, wrong expectations, non-discriminating tests, overlapping hunks)

## History
- 2026-11-16 b13: created from CooperBench
- 2026-11-16 b27: Sources line from the CooperBench repo
- 2026-11-17 b120: Sources line from the CooperBench repo study; statement unchanged
