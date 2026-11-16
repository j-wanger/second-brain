---
name: "A best-of-N gain from a small localizer lacked single-sample and cost lines"
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
A 4B first-mistake localizer used for best-of-N selection reached 90.2% on one terminal benchmark and 78.0% on a software benchmark, compared against other agents' single tries, not against its own single sample, an oracle or the cost of N runs.

## Sources
- notes/items/arxiv-org-abs-2609-17930.md: v1 reports no localizer accuracy; the software gain is about 2 points

## History
- 2026-11-16 b42: created from the first-mistake localization preprint
