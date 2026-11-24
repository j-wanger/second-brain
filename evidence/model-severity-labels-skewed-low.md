---
name: "A model severity labeller erred toward lower severity than humans"
kind: finding
attached_to:
  - {to: surrogate-scores-cut-eval-labels, as: evidence+}
---
Against human audit labels on a three-point scale, a model's severity labels for review findings were 62.9% exact; where they disagreed, humans rated an issue more severe roughly nine times as often as less severe.

## Sources
- sources/repos/review-bench__ReviewBench.md: docs/METHODOLOGY.md; disagreement counts not given; the classifier model changed between label rounds; human audit by the authors' working group

## History
- 2026-11-23 b177: created from ReviewBench note item 11 (measurement lens)
