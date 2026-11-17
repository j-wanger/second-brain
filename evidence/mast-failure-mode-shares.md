---
name: Multi-agent failures grouped into a few common modes
kind: finding
attached_to:
  - {to: error-analysis-before-evaluators, as: evidence+}
---
Coding over 150 multi-agent traces from five frameworks gave 14 failure modes; step repetition (15.7%), reasoning-action mismatch (13.2%), unaware of stopping conditions (12.4%) and disobeying the task spec (11.8%) led, while several modes stayed under 2%.

## Sources
- notes/items/arxiv-org-abs-2503-13657.md: MAST sections 3-4; annotator agreement refined to kappa 0.88

## History
- 2026-11-16 b50: created from MAST
