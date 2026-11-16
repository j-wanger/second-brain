---
name: A value derived from a labelled estimate was stated as fact
kind: finding
attached_to:
  - {to: tool-output-states-its-limits, as: evidence-}
---
Agents hedged a number labelled as an estimate but then stated a value derived from it as fact, and mislabelled IDs even when they carried a namespace tag.

## Sources
- notes/items/arxiv-org-abs-2610-32110.md: residual failures under the disclosed text

## History
- 2026-11-16 b19: created from the formatter-overclaim paper
- 2026-11-16 f-b19: evidence+ changed to evidence- (verifier b19, log 2212: residual failures under the disclosed text show where stating the limit did not stop the overclaim)
