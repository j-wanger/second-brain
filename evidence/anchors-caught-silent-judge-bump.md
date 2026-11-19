---
name: Anchors attributed a silent judge change to the judge
kind: finding
attached_to:
  - {to: anchors-separate-judge-drift, as: evidence+}
  - {to: remeasure-checker-on-change, as: evidence+}
---
On replayed monitoring streams, a real silent bump to a newer judge model was attributed to the judge in 60 of 60 runs with no judge-to-system errors; a strict-prompt judge change was attributed correctly 110 of 120 times at W=300.

## Sources
- notes/items/arxiv-org-abs-2606-15474.md: Section 5; all experiments replay a one-time cached score set from two public rated datasets, 60 seeds, horizon 1200

## History
- 2026-11-17 b76: created from the judge-drift attribution paper
- 2026-11-19 b168: attached to remeasure-checker-on-change as evidence+ (promotion pass): a silent judge-model change was caught only by rescoring labelled anchors
