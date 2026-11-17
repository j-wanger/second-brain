---
status: dropped
dropped_why: "verifier b76 (log 11750): a cost figure neither supports nor limits anchors telling judge drift from system drift; kept as a detail on the idea's Implementations line"
name: Sampled strong judging plus anchors cost about two thirds of judging all
kind: finding
attached_to:
  - {to: anchors-separate-judge-drift, as: evidence+}
---
Scoring every item with a cheap judge, a sampled share with the strong judge, and adding anchors cost about 0.64 of strong-judging every item.

## Sources
- notes/items/arxiv-org-abs-2606-15474.md: Section 5, featured setup with a strong-judge share of 0.3

## History
- 2026-11-17 b76: created from the judge-drift attribution paper
- 2026-11-17 f-b76: dropped (verifier b76, log 11750); the 0.64 cost moved to the anchors-separate-judge-drift Implementations line
